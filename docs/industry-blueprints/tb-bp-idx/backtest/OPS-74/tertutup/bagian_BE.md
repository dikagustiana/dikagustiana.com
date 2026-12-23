## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas perangkat lunak:
- **Engine implementasi (E8)**, jasa berbasis jam orang: paket implementasi modul dan dukungan berbayar per jam. Kanalnya `implementasi dan kustomisasi` dan `dukungan berbayar berbasis jam`. Nomor kebijakannya K-10 sampai K-37.
- **Engine langganan (E10)**, langganan dan lisensi: paket langganan perusahaan, paket langganan usaha kecil dan menengah, dan lisensi perpetual dengan pemeliharaan. Kanalnya `langganan perusahaan`, `langganan usaha kecil dan menengah`, `lisensi perpetual`, dan `pemeliharaan dan dukungan berulang`. Nomor kebijakannya K-210 sampai K-237.

Aliran antar keduanya (penjualan internal, biaya bersama, eliminasi, dan lingkup kanal) ada di K-240 sampai K-243. Lapis umum memakai keenam kanal sekaligus (K-240). Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal milik engine itu; kanal milik engine lain bernilai nol di engine ini walaupun isiannya diisi.

### B.1 Engine implementasi (E8)

Satuan layanan E8 berbeda per lini jasa `p`:
- lini `implementasi dan kustomisasi`: **paket implementasi** (satu paket modul untuk satu pelanggan);
- lini `dukungan berbayar berbasis jam`: **jam dukungan** yang ditagih.

Hitungan volume dan pendapatan per lini jasa `p` dan kanal `c`; hitungan jam per peran `r`; hitungan alat per sumber daya berkapasitas `s` (lingkungan uji). Di masukan ini lini implementasi hanya diisi di kanal `implementasi dan kustomisasi` dan lini dukungan hanya di kanal `dukungan berbayar berbasis jam`. Orang, unit, dan jam boleh pecahan; tidak ada pembulatan.

**K-10 Tenaga langsung per peran dan jam tersedia.** Per peran:
- Orang bulanan peran = jumlah orang kelompok LANGSUNG (K-50) × porsi peran. Di masukan ini porsi ketiga peran berjumlah 0,45. Sisanya (55% orang LANGSUNG) adalah tenaga teknologi E10 dan tidak masuk peran mana pun; selisih ini hanya memunculkan cek (memo) dan **tidak** mengubah hitungan.
- Pekerja harian peran diisi langsung (orang).
- Hari hadir per orang = hari kerja bulan itu (K-05) − hari tidak hadir per orang peran itu.
- Jam tersedia reguler = (orang bulanan peran + pekerja harian peran) × jam kerja per orang per hari × hari hadir per orang.
- Jam kapasitas = jam tersedia reguler + jam lembur terencana peran itu. Jam lembur **hanya menambah kapasitas**; biaya lembur dihitung lewat persen lembur di K-51 dan tidak bergantung pada jam ini.
- Jam pekerja harian = pekerja harian peran × jam kerja per orang per hari × hari hadir per orang. Angka ini dasar upah harian (K-52).

Input: L3.OPS74.PORSI_PERAN_E8 (mengisi L2.E8.PORSI_PERAN), L3.OPS74.HC_HARIAN_R_E8 (mengisi L2.E8.HC_HARIAN_R), L3.OPS74.JAM_SHIFT_E8 (mengisi L2.E8.JAM_SHIFT), L3.OPS74.HARI_ABSEN_E8 (mengisi L2.E8.HARI_ABSEN), L3.OPS74.JAM_LEMBUR_E8 (mengisi L2.E8.JAM_LEMBUR), L1.1.HARI_LIBUR. Jangan mengisi kelima baris L2 itu.

**K-11 Lingkungan uji (sumber daya berkapasitas).** Per sumber daya: jam alat tersedia = jumlah unit × jam operasi per unit per hari × hari kerja bulan itu × (1 − porsi waktu henti). Jam alat tersedia **tidak membatasi volume dan tidak menimbulkan biaya**; ia hanya dipakai utilisasi alat dan cek kapasitas alat (memo). Jam alat yang dibutuhkan per lini jasa dihitung di K-22 dan menjadi dasar alokasi pool.
Input: L3.OPS74.UNIT_ALAT_E8 (mengisi L2.E8.UNIT_ALAT), L3.OPS74.JAM_OPERASI_ALAT_E8 (mengisi L2.E8.JAM_OPERASI_ALAT), L3.OPS74.HENTI_ALAT_PCT_E8 (mengisi L2.E8.HENTI_ALAT_PCT). Jangan mengisi ketiga baris L2 itu.

**K-11a Shift tambahan.** Kedua engine **tidak punya** blok shift: tidak ada shift dasar, shift cadangan, biaya shift, atau pembulatan ke atas. Jam dibutuhkan yang melebihi jam kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan; ia hanya memunculkan cek kapasitas (memo).

**K-12 Volume.** Per lini jasa × kanal:
1. Permintaan diisi langsung dalam satuan lini (paket atau jam).
2. Volume dilayani dan ditagih = permintaan − permintaan ditolak karena kapasitas.
3. Volume setelah skenario (**unit ditagih**) = butir 2 × (1 + skenario volume). Inilah "unit terjual" lapis umum (per kanal: jumlah atas lini).
4. Volume dikerjakan tanpa tagihan diisi langsung dan **tidak** terkena skenario volume.

Per lini jasa (jumlah atas kanal):
- unit ditagih = jumlah butir 3;
- unit tanpa tagihan = jumlah butir 4;
- **unit dikerjakan** = unit ditagih + unit tanpa tagihan.

Pendapatan memakai unit ditagih. Jam, bahan, perjalanan dinas, dan subkontraktor memakai unit dikerjakan. Volume tidak dibatasi kapasitas orang atau alat.
Input: L3.OPS74.PERMINTAAN_E8 (mengisi L2.E8.PERMINTAAN), L3.OPS74.TOLAK_UNIT_E8 (mengisi L2.E8.TOLAK_UNIT), L3.OPS74.VOL_TAK_TAGIH_E8 (mengisi L2.E8.VOL_TAK_TAGIH). Jangan mengisi ketiga baris L2 itu.

**K-13 Tarif dan pendapatan kotor.** Pendapatan diakui pada bulan pekerjaan dikerjakan. Per lini jasa × kanal:
- Tarif setelah skenario = tarif per unit × (1 + skenario harga). Tidak diindeks.
- Pendapatan kotor = unit ditagih (K-12 butir 3) × tarif setelah skenario.

Input: L3.OPS74.HARGA_E8 (mengisi L2.E8.HARGA; jangan mengisi L2.E8.HARGA).

**K-14 Diskon kontrak dan potongan SLA.** Per lini jasa × kanal:
- Diskon kontrak = pendapatan kotor × persen diskon kontrak.
- Potongan SLA dan KPI = (pendapatan kotor − diskon kontrak) × persen potongan. Potongan ini dihitung **setelah** diskon kontrak.

Keduanya mengurangi pendapatan.
Input: L3.OPS74.DISKON_PCT_E8 (mengisi L2.E8.DISKON_PCT), L3.OPS74.POTONGAN_SLA_PCT_E8 (mengisi L2.E8.POTONGAN_SLA_PCT). Jangan mengisi kedua baris L2 itu.

**K-15 Pendapatan penagihan ulang biaya perjalanan.** Per lini jasa = biaya perjalanan dinas lini itu (K-26, sudah diindeks) × porsi biaya perjalanan yang ditagihkan ulang × (unit ditagih ÷ unit dikerjakan lini itu, K-12). Jadi hanya perjalanan untuk pekerjaan yang **ditagih** yang ditagihkan ulang; perjalanan untuk unit tanpa tagihan tidak. Bila unit dikerjakan nol, pos ini nol. Di masukan ini hanya lini implementasi yang menagih ulang (60%), dan faktor itu di bawah 1 di ketiga bulan (Januari 45 ÷ 47). Ketentuannya:
- diakui pada bulan yang sama dan dianggap **diterima tunai** bulan itu, sehingga tidak menimbulkan piutang dan tidak ikut aset kontrak;
- seluruhnya kena PPN keluaran tanpa porsi kena PPN kanal (K-80);
- bukan bagian pendapatan neto per kanal, bukan dasar komisi lapis umum (K-41), dan tidak ikut penjualan internal (K-242);
- tidak mengurangi biaya perjalanan dinas di beban pokok, yang tetap memuat perjalanan untuk unit tanpa tagihan.

Pendapatan ini masuk pendapatan bersih laporan sebagai pendapatan sampingan (K-242).
Input: L3.OPS74.TAGIH_DINAS_PCT_E8 (mengisi L2.E8.TAGIH_DINAS_PCT; jangan mengisi L2.E8.TAGIH_DINAS_PCT).

**K-16 Pendapatan neto E8.** Pendapatan neto per lini jasa × kanal = pendapatan kotor − diskon kontrak − potongan SLA. Pendapatan neto per kanal (jumlah atas lini) dipakai sebagai:
- dasar komisi lapis umum (K-41);
- dasar penjualan internal (K-242);
- dasar aset kontrak dan pengakuan dari uang muka (K-19).

Pendapatan neto bukan dasar piutang dan bukan dasar PPN: piutang memakai dasar tagihan, dan PPN memakai dasar tagihan ditambah uang muka kontrak diterima (K-19). Pendapatan bersih di laporan dibentuk di K-242.

**K-17 Isian E8 yang tidak dipakai.** Harga beli bahan dalam rupiah kosong; harga bahan seluruhnya dari harga USD (K-24).
Input: L3.OPS74.HARGA_LOKAL_E8 (mengisi L2.E8.HARGA_LOKAL; kosong; jangan mengisi L2.E8.HARGA_LOKAL).

**K-18 Beban penjualan khusus E8.** Nominal rupiah per kanal per bulan, diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L3.OPS74.BEBAN_JUAL_LAIN_E8 (mengisi L2.E8.BEBAN_JUAL_LAIN; jangan mengisi L2.E8.BEBAN_JUAL_LAIN).

**K-19 Aset kontrak, uang muka kontrak, dan dasar tagihan.** Per kanal, berurutan:
1. **Aset kontrak (pekerjaan selesai belum ditagih)**, saldo akhir = pendapatan neto kanal bulan itu (K-16) × hari pekerjaan selesai belum ditagih ÷ hari kalender. Saldo dihitung ulang tiap bulan.
2. **Uang muka kontrak diterima** diisi per bulan (nominal). Uang itu diterima tunai pada bulan diisi dan menambah liabilitas kontrak sebesar nominalnya. Isiannya **tanpa PPN**; PPN-nya terutang pada bulan diterima (butir 6) dan ditagih di atas nominal itu.
3. **Pendapatan diakui dari uang muka** = yang **lebih kecil** antara (saldo liabilitas kontrak akhir bulan lalu + uang muka diterima bulan itu) dan pendapatan neto kanal bulan itu.
4. **Liabilitas kontrak**, saldo akhir = saldo bulan lalu + uang muka diterima − pendapatan diakui dari uang muka.
5. **Dasar tagihan** = pendapatan neto kanal − (aset kontrak akhir − aset kontrak akhir bulan lalu) − pendapatan diakui dari uang muka. Angka ini boleh negatif dan tidak dibatasi nol.
6. **Dasar PPN keluaran** = (dasar tagihan (butir 5) + uang muka kontrak diterima bulan itu (butir 2)) × (1 − porsi penjualan internal kanal itu, K-242). Angka ini belum dikali porsi kena PPN (K-80).
7. **Dasar piutang** = dasar tagihan (butir 5) × (1 − porsi penjualan internal kanal itu), **tanpa** uang muka diterima, karena uang muka masuk tunai (K-90).

Akibatnya:
- PPN atas uang muka dipungut sekali, saat uangnya diterima. Saat uang muka itu diakui sebagai pendapatan tidak ada PPN lagi dan tidak timbul piutang, karena bagian itu sudah dikurangkan dari dasar tagihan;
- porsi internal juga mengurangi uang muka di dasar PPN: di kanal `implementasi dan kustomisasi` hanya 80% uang muka diterima yang masuk dasar PPN, walaupun seluruh uang mukanya diterima tunai dan masuk liabilitas kontrak;
- aset kontrak dan liabilitas kontrak dihitung dari pendapatan neto **sebelum** porsi internal.

**Saldo pembuka uang muka kontrak** (400 juta di kanal `implementasi dan kustomisasi`) dianggap **sudah dipungut PPN-nya sebelum horizon**: ia tidak masuk dasar PPN keluaran di bulan mana pun, juga tidak saat diakui sebagai pendapatan. Di masukan ini uang muka diterima hanya di kanal itu: 600 juta di Januari dan 450 juta di Maret.

Aset kontrak masuk "aset operasi lain engine" (K-95); liabilitas kontrak masuk "liabilitas operasi lain engine" (K-96). Uang muka kontrak di sini terpisah dari uang muka pelanggan lapis umum (K-93).
Input: L3.OPS74.HARI_BELUM_TAGIH_E8 (mengisi L2.E8.HARI_BELUM_TAGIH), L3.OPS74.UM_KONTRAK_TERIMA_E8 (mengisi L2.E8.UM_KONTRAK_TERIMA). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E8.ASET_BELUM_TAGIH dan L2.E8.PDPT_MUKA per kanal.

### B.2 Engine langganan (E10)

Objek biaya E10 adalah **paket** `o`; setiap pendapatan dihitung per pasangan paket dan kanal `(o, c)`. Ada tiga paket:
- `paket langganan perusahaan` di kanal `langganan perusahaan`;
- `paket langganan usaha kecil dan menengah` di kanal `langganan usaha kecil dan menengah`;
- `paket lisensi perpetual dengan pemeliharaan` di dua kanal: `lisensi perpetual` (lisensi baru) dan `pemeliharaan dan dukungan berulang` (basis terpasang dan pelanggan pemeliharaan).

Pasangan paket dan kanal yang tidak diisi bernilai nol. Satuan volume E10 adalah **pelanggan**, kecuali pemakaian (transaksi per pelanggan), lisensi, dan perangkat (unit). Pelanggan boleh pecahan. Angka E10 yang diindeks inflasi hanya biaya dukungan (K-229) dan pool tunai (K-231, K-232).

**K-210 Mode tagih per paket.** Porsi prabayar paket menentukan cara tagih pendapatan berulang:
- porsi 1: prabayar penuh, seluruh pendapatan berulang diakui dari saldo diterima di muka (K-220);
- porsi kosong: pascabayar, ditagih sesudah dipakai (K-221);
- porsi di antara 0 dan 1: pendapatan berulang dibagi menurut porsi itu.

Di masukan ini paket perusahaan berporsi 0,4, paket usaha kecil dan menengah 0,5, dan paket lisensi kosong. Pendapatan lisensi, pemeliharaan, perangkat, dan aktivasi **bukan** pendapatan berulang; mode tagih tidak berlaku untuknya (K-222).
Input: L3.OPS74.PORSI_PRABAYAR_E10 (mengisi L2.E10.PORSI_PRABAYAR; jangan mengisi L2.E10.PORSI_PRABAYAR).

**K-211 Pelanggan.** Per paket dan kanal, berurutan:
1. Pelanggan baru setelah skenario = pelanggan baru × (1 + skenario volume).
2. Pelanggan berhenti = pelanggan akhir bulan lalu × tingkat berhenti paket itu. Tingkat berhenti tidak dikenakan pada pelanggan baru bulan itu.
3. Pelanggan akhir = pelanggan akhir bulan lalu + pelanggan baru setelah skenario − pelanggan berhenti.
4. Pelanggan ditagih = pelanggan akhir bulan lalu − pelanggan berhenti + pelanggan baru setelah skenario × porsi bulan pelanggan baru ditagih.
5. Pelanggan ditagih per paket = jumlah butir 4 atas kanal.

Pelanggan ditagih adalah dasar pendapatan paket tetap, pemakaian, kredit SLA, biaya per pemakaian, dukungan, beban kapasitas, dan pool. Pelanggan baru setelah skenario adalah dasar perangkat bundel dan kebutuhan perangkat (K-215a, K-228), aktivasi (K-215b), dan komisi dikapitalisasi (K-223). Pelanggan akhir bulan lalu adalah dasar komisi perpanjangan (K-223).

Paket lisensi punya pelanggan pemeliharaan di kanal `pemeliharaan dan dukungan berulang` (saldo awal, tanpa pelanggan baru). Pelanggan itu **tidak** menghasilkan pendapatan paket tetap (harga paket kosong), tetapi ikut biaya per pemakaian, dukungan, beban kapasitas, dan basis pool. Pendapatan pemeliharaan tidak memakai pelanggan ini (K-215).
Input: L3.OPS74.PEL_BARU_E10 (mengisi L2.E10.PEL_BARU), L3.OPS74.CHURN_PCT_E10 (mengisi L2.E10.CHURN_PCT), L3.OPS74.PORSI_AKTIF_BARU_E10 (mengisi L2.E10.PORSI_AKTIF_BARU). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E10.PEL_AKHIR per paket dan kanal.

**K-212 Pendapatan paket tetap.**
- Harga paket setelah skenario = harga paket per pelanggan per bulan × (1 + skenario harga). Tidak diindeks.
- Pendapatan paket tetap = pelanggan ditagih (K-211 butir 4) × harga paket setelah skenario.

Input: L3.OPS74.ARPU_E10 (mengisi L2.E10.ARPU; jangan mengisi L2.E10.ARPU).
Saldo awal: L2.E10.ARPU_BP (harga paket Desember 2026; hanya dipakai pos memo ARR, bagian O).

**K-213 Pendapatan pemakaian berjenjang (transaksi).** Per paket dan kanal:
1. Untuk setiap jenjang `t`, satuan di jenjang itu = pemakaian per pelanggan, dibatasi batas atas jenjang, dikurangi batas bawah jenjang; bila hasilnya negatif dipakai nol. Batas atas yang kosong berarti tanpa batas, jadi pada jenjang itu dipakai pemakaian per pelanggan penuh sebelum dikurangi batas bawah.
2. Tagihan pemakaian per pelanggan = jumlah atas jenjang dari (satuan di jenjang × tarif jenjang), lalu × (1 + skenario harga). Tidak diindeks.
3. Pendapatan pemakaian = pelanggan ditagih × tagihan pemakaian per pelanggan.
4. Volume tertagih = pelanggan ditagih × pemakaian per pelanggan. Volume ini tidak dibatasi jenjang dan menjadi dasar kompensasi tarif (K-214a) dan pos memo susut (K-229a).

Contoh: pemakaian 1.400 transaksi, jenjang dasar 0–1.000 bertarif 25, dan jenjang tambahan mulai 1.000 tanpa batas atas bertarif 15. Tagihan per pelanggan = 25 × 1.000 + 15 × 400 = 31.000.
Input: L3.OPS74.VOL_PEL_E10 (mengisi L2.E10.VOL_PEL), L3.OPS74.BATAS_BAWAH_E10 (mengisi L2.E10.BATAS_BAWAH), L3.OPS74.BATAS_ATAS_E10 (mengisi L2.E10.BATAS_ATAS), L3.OPS74.TARIF_JENJANG_E10 (mengisi L2.E10.TARIF_JENJANG). Jangan mengisi keempat baris L2 itu.

**K-214 Diskon dan kredit SLA.** Per paket dan kanal:
- Diskon dan promo = (pendapatan paket tetap + pendapatan pemakaian) × persen diskon.
- Kredit SLA = menit henti di atas target × tarif kredit per menit per pelanggan × pelanggan ditagih. Menit henti di atas target = menit henti paket itu − menit target SLA; bila negatif dipakai nol. Di masukan ini kredit hanya timbul di paket perusahaan bulan Februari.

Keduanya mengurangi pendapatan neto dan pendapatan berulang (K-216). Keduanya **tidak** dihitung atas kompensasi, lisensi, pemeliharaan, perangkat, atau aktivasi, dan tidak menimbulkan kas tersendiri.
Input: L3.OPS74.DISKON_PCT_E10 (mengisi L2.E10.DISKON_PCT), L3.OPS74.MENIT_HENTI_E10 (mengisi L2.E10.MENIT_HENTI), L3.OPS74.MENIT_TARGET_E10 (mengisi L2.E10.MENIT_TARGET), L3.OPS74.TARIF_KREDIT_E10 (mengisi L2.E10.TARIF_KREDIT). Jangan mengisi keempat baris L2 itu.

**K-214a Kompensasi tarif (subsidi program digitalisasi).** Kompensasi = volume tertagih (K-213 butir 4) × kompensasi per satuan. Di masukan ini hanya paket usaha kecil dan menengah. Ketentuannya:
- tidak diindeks dan tidak terkena skenario harga;
- masuk pendapatan kotor (K-216), tetapi tidak dikurangi diskon atau kredit SLA dan **bukan** pendapatan berulang;
- seluruhnya diperlakukan sebagai pendapatan **pascabayar** walaupun paketnya sebagian prabayar (K-221).

Input: L3.OPS74.KOMPENSASI_UNIT_E10 (mengisi L2.E10.KOMPENSASI_UNIT; jangan mengisi L2.E10.KOMPENSASI_UNIT).

**K-215 Lisensi perpetual dan pemeliharaan.** Per paket dan kanal:
1. Lisensi diserahkan = lisensi baru × (1 + skenario volume).
2. Harga lisensi setelah skenario = harga lisensi hasil alokasi pasangan paket dan kanal itu × (1 + skenario harga). Tidak diindeks.
3. Pendapatan lisensi = lisensi diserahkan × harga lisensi setelah skenario. Diakui seluruhnya pada bulan penyerahan.
4. Lisensi terpasang akhir = lisensi terpasang akhir bulan lalu + lisensi diserahkan. Lisensi terpasang tidak dikurangi pelanggan berhenti.
5. Pendapatan pemeliharaan = lisensi terpasang akhir **bulan lalu** × harga lisensi setelah skenario × tarif pemeliharaan tahunan ÷ 12.

Semua hitungan memakai pasangan paket dan kanal yang **sama**. Akibatnya:
- Basis terpasang lama ada di kanal `pemeliharaan dan dukungan berulang` dan menghasilkan pemeliharaan di kanal itu.
- Lisensi baru diserahkan di kanal `lisensi perpetual`. Lisensi itu menambah basis terpasang **kanal lisensi** dan menghasilkan pemeliharaan di kanal lisensi mulai bulan berikutnya. Basis itu tidak dipindah ke kanal pemeliharaan.
- Harga lisensi diisi untuk kedua kanal. Di kanal pemeliharaan harga itu hanya dipakai butir 5, karena tidak ada lisensi baru di sana.

Contoh Februari, kanal lisensi: 4 lisensi Januari × 450 jt × 20% ÷ 12 = 30 jt. Pendapatan lisensi dan pemeliharaan bukan pendapatan berulang. Keduanya tidak terkena diskon, kredit SLA, atau mode tagih, sehingga seluruhnya ditagih pada bulan diakui (K-222).
Input: L3.OPS74.LIS_BARU_E10 (mengisi L2.E10.LIS_BARU), L3.OPS74.HARGA_LISENSI_E10 (mengisi L2.E10.HARGA_LISENSI), L3.OPS74.PORSI_PEMELIHARAAN_E10 (mengisi L2.E10.PORSI_PEMELIHARAAN). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E10.LIS_TERPASANG per paket dan kanal.

**K-215a Perangkat bundel dan aset kontrak bundel.** Pelanggan baru mendapat perangkat: paket perusahaan satu perangkat gerbang, paket usaha kecil dan menengah satu perangkat akses. Sebagian perangkat dijual kepada pelanggan sebagai bagian kontrak berlangganan (porsi dijual); sisanya dipasang dan dimiliki perusahaan (K-228). Per paket, kanal, dan jenis perangkat `v`:
1. Perangkat bundel diserahkan = pelanggan baru setelah skenario × perangkat per pelanggan baru × porsi dijual jenis itu.
2. Harga perangkat hasil alokasi, per paket dan jenis = (harga perangkat ditagih ke pelanggan + imbalan layanan berulang selama komitmen paket itu) × harga jual berdiri sendiri perangkat ÷ (harga jual berdiri sendiri perangkat + harga jual berdiri sendiri layanan berulang paket itu). Harga tidak diindeks dan tidak terkena skenario.
3. Pendapatan perangkat = jumlah atas jenis dari (perangkat bundel diserahkan × harga hasil alokasi). Diakui seluruhnya pada bulan penyerahan.
4. Perangkat ditagih = jumlah atas jenis dari (perangkat bundel diserahkan × harga perangkat ditagih).
5. Realisasi aset kontrak bundel = aset kontrak bundel akhir bulan lalu ÷ umur pelanggan paket itu. Realisasi mengurangi pendapatan neto dan pendapatan berulang (K-216).
6. Aset kontrak bundel akhir = saldo bulan lalu + pendapatan perangkat − perangkat ditagih − realisasi. Saldo positif adalah aset operasi lain engine (K-95).

Contoh paket perusahaan, perangkat gerbang: (5 jt + 360 jt) × 15 jt ÷ (15 jt + 384 jt) = 13.721.804,51 per unit; 12 pelanggan baru × 1 × 0,3 = 3,6 unit.

Pembagi di butir 2 dihitung untuk **setiap** pasangan paket dan jenis perangkat, juga pasangan tanpa perangkat. Beban pokok perangkat yang dijual ada di K-228.
Input: L3.OPS74.PERANGKAT_BARU_E10 (mengisi L2.E10.PERANGKAT_BARU), L3.OPS74.PORSI_DIJUAL_E10 (mengisi L2.E10.PORSI_DIJUAL), L3.OPS74.BAYAR_PERANGKAT_E10 (mengisi L2.E10.BAYAR_PERANGKAT), L3.OPS74.SSP_PERANGKAT_E10 (mengisi L2.E10.SSP_PERANGKAT), L3.OPS74.SSP_BERULANG_E10 (mengisi L2.E10.SSP_BERULANG), L3.OPS74.KOMITMEN_KONTRAK_E10 (mengisi L2.E10.KOMITMEN_KONTRAK), L3.OPS74.UMUR_PELANGGAN_E10 (mengisi L2.E10.UMUR_PELANGGAN). Jangan mengisi ketujuh baris L2 itu.
Saldo awal: L2.E10.ASET_BUNDEL per paket dan kanal.

**K-215b Biaya aktivasi ditangguhkan.** Per paket dan kanal:
- Aktivasi ditagih = pelanggan baru setelah skenario × biaya aktivasi per pelanggan baru. Tidak diindeks.
- Pendapatan aktivasi = saldo aktivasi ditangguhkan akhir **bulan lalu** ÷ umur pelanggan paket itu. Aktivasi yang ditagih bulan itu baru diakui mulai bulan berikutnya.
- Saldo aktivasi ditangguhkan akhir = saldo bulan lalu + ditagih − pendapatan. Saldo ini liabilitas operasi lain engine (K-96).

Input: L3.OPS74.BIAYA_AKTIVASI_E10 (mengisi L2.E10.BIAYA_AKTIVASI; jangan mengisi L2.E10.BIAYA_AKTIVASI). Umur pelanggan: K-215a.
Saldo awal: L2.E10.SALDO_AKTIVASI per paket dan kanal.

**K-216 Pendapatan berulang, kotor, dan neto E10.** Per paket dan kanal:
- Pendapatan berulang = pendapatan paket tetap + pendapatan pemakaian − diskon − kredit SLA − realisasi aset kontrak bundel.
- Pendapatan kotor = pendapatan paket tetap + pendapatan pemakaian + kompensasi tarif + pendapatan lisensi + pendapatan pemeliharaan + pendapatan perangkat + pendapatan aktivasi + **pendapatan saldo prabayar kedaluwarsa** (K-220).
- Pendapatan neto = pendapatan kotor − diskon − kredit SLA − realisasi aset kontrak bundel.

Pendapatan neto E10 per kanal = jumlah atas paket di kanal itu. Angka ini dasar komisi lapis umum (K-41). Ia **bukan** dasar piutang atau dasar PPN (K-222). E10 tidak punya pendapatan sampingan dan, di masukan ini, tidak menjual ke engine lain (porsi penjualan internal E10 kosong, K-242).

---

## C. Dana pelanggan, tagihan, jam kerja, dan biaya langsung

Bagian C.1 membentuk saldo neraca E10 dan tidak mengubah laba kecuali disebut. Bagian C.2 menghitung jam dan biaya langsung E8. Saldo yang dihitung ulang dari hari memakai hari kalender **bulan itu** (K-05).

### C.1 Engine langganan (E10): saldo pelanggan, tagihan, komisi, dan pungutan

**K-220 Saldo prabayar (pendapatan diterima di muka).** Per paket dan kanal, berurutan:
1. Pendapatan diakui dari saldo prabayar = pendapatan berulang (K-216) × porsi prabayar (K-210).
2. Pendapatan kedaluwarsa = saldo prabayar akhir bulan lalu × porsi kedaluwarsa. Masuk pendapatan kotor (K-216).
3. Target saldo = butir 1 × hari cakupan saldo prabayar ÷ hari kalender.
4. Kas diterima di muka = target − saldo bulan lalu + butir 1 + butir 2; bila negatif, nol.
5. Saldo prabayar akhir = saldo bulan lalu + kas diterima − butir 1 − butir 2. Bila kas diterima tidak terpotong batas nol, saldo akhir sama dengan target.

Saldo prabayar adalah liabilitas operasi lain engine (K-96). Kas diterima di muka adalah dasar PPN keluaran (K-222) tetapi tidak menimbulkan piutang.
Input: L3.OPS74.HARI_MUKA_E10 (mengisi L2.E10.HARI_MUKA), L3.OPS74.PORSI_KEDALUWARSA_E10 (mengisi L2.E10.PORSI_KEDALUWARSA). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E10.SALDO_MUKA per paket dan kanal.

**K-221 Pendapatan pascabayar dan pendapatan belum ditagih.** Per paket dan kanal:
- Pendapatan pascabayar = pendapatan berulang × (1 − porsi prabayar) + kompensasi tarif (K-214a).
- Saldo pendapatan belum ditagih = pendapatan pascabayar bulan itu × hari pemakaian belum ditagih ÷ hari kalender. Dihitung ulang setiap bulan.

Pendapatan lisensi, pemeliharaan, perangkat, aktivasi, dan kedaluwarsa **tidak** masuk dasar ini. Saldo ini aset operasi lain engine (K-95).
Input: L3.OPS74.HARI_BELUM_TAGIH_E10 (mengisi L2.E10.HARI_BELUM_TAGIH; jangan mengisi L2.E10.HARI_BELUM_TAGIH).
Saldo awal: L2.E10.ASET_BELUM_TAGIH per paket dan kanal.

**K-222 Tagihan terbit, dasar piutang, dan dasar PPN E10.** Per paket dan kanal, tagihan terbit selain prabayar dihitung sebagai:
- pendapatan neto (K-216)
- − pendapatan diakui dari saldo prabayar (K-220 butir 1)
- − pendapatan kedaluwarsa (K-220 butir 2)
- − kenaikan saldo pendapatan belum ditagih (K-221: saldo akhir − saldo akhir bulan lalu)
- \+ kenaikan saldo aktivasi ditangguhkan (K-215b)
- − kenaikan aset kontrak bundel (K-215a).

Penurunan saldo masuk dengan tanda sebaliknya. Dengan cara ini tagihan terbit memuat:
- seluruh lisensi dan pemeliharaan bulan itu;
- aktivasi ditagih dan perangkat ditagih pada bulan penagihan;
- bagian pascabayar yang lewat dari saldo belum ditagih.

Per kanal E10:
- Dasar piutang = jumlah tagihan terbit atas paket × (1 − porsi penjualan internal E10 kanal itu).
- Dasar PPN keluaran = jumlah atas paket dari (tagihan terbit + kas diterima di muka, K-220 butir 4) × (1 − porsi penjualan internal E10 kanal itu).

Pendapatan kedaluwarsa tidak dikenai PPN lagi; kas prabayar sudah dikenai PPN saat diterima.

**K-223 Biaya memperoleh kontrak dan komisi perpanjangan.** Per paket dan kanal:
- Komisi dikapitalisasi = pelanggan baru setelah skenario (K-211) × komisi inkremental per pelanggan baru. Dibayar tunai bulan itu, tanpa PPN, dan tidak lewat laba rugi.
- Amortisasi = saldo aset biaya memperoleh kontrak akhir bulan lalu ÷ umur pelanggan paket itu. Komisi yang dikapitalisasi bulan itu baru diamortisasi mulai bulan berikutnya.
- Saldo aset akhir = saldo bulan lalu + dikapitalisasi − amortisasi. Saldo ini aset operasi lain engine (K-95).
- Komisi perpanjangan = pelanggan akhir **bulan lalu** × porsi pelanggan memasuki perpanjangan × komisi perpanjangan per pelanggan. Dibebankan langsung. Di masukan ini hanya paket perusahaan.

Amortisasi dan komisi perpanjangan masuk beban penjualan (K-44). Komisi perpanjangan masuk dasar PPN masukan dan utang lain-lain (K-81, K-92); amortisasi tidak. Keduanya tidak masuk akrual.
Input: L3.OPS74.KOMISI_UNIT_E10 (mengisi L2.E10.KOMISI_UNIT), L3.OPS74.PORSI_PERPANJANG_E10 (mengisi L2.E10.PORSI_PERPANJANG), L3.OPS74.KOMISI_PERP_UNIT_E10 (mengisi L2.E10.KOMISI_PERP_UNIT). Jangan mengisi ketiga baris L2 itu. Umur pelanggan: K-215a.
Saldo awal: L2.E10.ASET_KOMISI per paket dan kanal.

**K-224 Pungutan regulator.** Per paket dan kanal:
- Pungutan = pendapatan **kotor** (K-216, termasuk kompensasi, perangkat, aktivasi, dan kedaluwarsa; sebelum diskon, kredit SLA, dan realisasi bundel) × persen pungutan kanal. Di masukan ini persen diisi untuk kedua kanal langganan (0,5%), tidak untuk kanal lisensi dan pemeliharaan. Pungutan masuk beban pokok paket (K-237).
- Saldo utang pungutan = jumlah pungutan semua paket dan kanal bulan itu × hari belum disetor ÷ hari kalender. Saldo ini liabilitas operasi lain engine (K-96). Sisanya dianggap dibayar tunai.

Pungutan tidak masuk dasar PPN masukan, akrual, atau utang lain-lain.
Input: L3.OPS74.PUNGUTAN_PCT_E10 (mengisi L2.E10.PUNGUTAN_PCT), L3.OPS74.HARI_BAYAR_PUNGUTAN_E10 (mengisi L2.E10.HARI_BAYAR_PUNGUTAN). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E10.SALDO_PUNGUTAN.

### C.2 Engine implementasi (E8): jam kerja dan biaya langsung layanan

Semua biaya di bagian ini memakai **unit dikerjakan** per lini jasa (K-12), dan seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Jam orang per unit dan porsi jam tidak tertagih.** Per lini jasa × peran, jam orang per unit diisi langsung: jam per paket implementasi, atau jam per jam dukungan. Per lini jasa diisi tiga porsi:
- porsi pekerjaan ulang (revisi);
- porsi jam mutu dan penyeliaan tidak tertagih;
- porsi jam tunggu dan perjalanan tidak tertagih.

Ketiga porsi dikenakan pada jam orang per unit.
Input: L3.OPS74.JAM_UNIT_E8 (mengisi L2.E8.JAM_UNIT), L3.OPS74.ULANG_PCT_E8 (mengisi L2.E8.ULANG_PCT), L3.OPS74.QC_PCT_E8 (mengisi L2.E8.QC_PCT), L3.OPS74.TUNGGU_PCT_E8 (mengisi L2.E8.TUNGGU_PCT). Jangan mengisi keempat baris L2 itu.

**K-21 Jam dibutuhkan per peran, utilisasi, dan porsi kapasitas terserap.** Per peran, dijumlahkan atas lini jasa:
- Jam tertagih = unit ditagih lini × jam orang per unit (lini × peran).
- Jam pekerjaan tanpa tagihan = unit tanpa tagihan lini × jam orang per unit.
- Jam revisi = unit dikerjakan lini × jam orang per unit × porsi revisi lini.
- Jam mutu dan penyeliaan = unit dikerjakan lini × jam orang per unit × porsi mutu lini.
- Jam tunggu dan perjalanan = unit dikerjakan lini × jam orang per unit × porsi tunggu lini.
- **Jam dibutuhkan** peran = jumlah kelima angka di atas.

Lalu:
- Utilisasi total peran = jam dibutuhkan peran ÷ jam tersedia **reguler** peran (K-10, tanpa jam lembur); nol bila jam tersedia nol. Nilainya boleh di atas 1.
- **Utilisasi peran penentu** = utilisasi total yang **terbesar** di antara semua peran.
- **Porsi kapasitas orang terserap** = yang lebih kecil antara 1 dan (jumlah jam dibutuhkan semua peran ÷ jumlah jam **kapasitas** semua peran, termasuk jam lembur); nol bila jumlah jam kapasitas nol.

Jadi ada dua ukuran yang sengaja berbeda:
- utilisasi peran penentu (per peran, penyebut tanpa lembur) dipakai faktor serap overhead tetap (K-31);
- porsi kapasitas terserap (semua peran digabung, penyebut dengan lembur) dipakai pembebanan upah langsung (K-33).

Jam menganggur per peran dan utilisasi tertagih hanya memo.

**K-22 Jam orang dan jam alat per lini jasa (dasar alokasi).** Per lini jasa:
- Jam orang lini = unit dikerjakan × jumlah jam orang per unit semua peran × (1 + porsi revisi + porsi mutu + porsi tunggu).
- Jam alat lini = unit dikerjakan × jumlah jam lingkungan uji per unit semua sumber daya × (1 + porsi revisi). Porsi mutu dan porsi tunggu tidak menambah jam alat.

Jumlah jam orang semua lini sama dengan jumlah jam dibutuhkan semua peran (K-21).
Input: L3.OPS74.JAM_ALAT_UNIT_E8 (mengisi L2.E8.JAM_ALAT_UNIT; jangan mengisi L2.E8.JAM_ALAT_UNIT).

**K-23 Pemakaian bahan (lisensi alat bantu proyek).**
- Pemakaian rencana per lini jasa × bahan = unit dikerjakan lini × pemakaian standar per unit × (1 + porsi revisi lini) × (1 + persen selisih pemakaian dan kedaluwarsa bahan itu).
- Pemakaian per bahan = jumlah pemakaian rencana atas semua lini jasa.

Input: L3.OPS74.RESEP_E8 (mengisi L2.E8.RESEP), L3.OPS74.SELISIH_PAKAI_E8 (mengisi L2.E8.SELISIH_PAKAI). Jangan mengisi kedua baris L2 itu.

**K-24 Harga, rencana pembelian, dan stok bahan (satuan).** Per bahan:
- Harga beli setelah kurs dan skenario = (harga beli rupiah + harga beli USD × kurs bulan itu) × (1 + skenario bahan). Harga tanpa PPN dan **tidak diindeks inflasi**. Di masukan ini hanya harga USD yang diisi.
- Target stok akhir = pemakaian bahan itu **bulan berikut** (K-03) × hari stok ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu; bila negatif, nol.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah kurs dan skenario.

Jumlah nilai pembelian semua bahan adalah pembelian bahan E8: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.OPS74.HARGA_USD_E8 (mengisi L2.E8.HARGA_USD), L3.OPS74.DIO_BAHAN_E8 (mengisi L2.E8.DIO_BAHAN), L1.1.KURS. Jangan mengisi kedua baris L2 itu. Harga rupiah: K-17.
Saldo awal: stok per bahan (L2.E8.STOK_UNIT).

**K-25 Persediaan bahan: rata-rata tertimbang bulanan dan biaya bahan per lini.** Per bahan:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli); bila penyebutnya nol, nol.
- Nilai bahan dipakai = pemakaian per bahan (K-23) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai bahan dipakai.

Biaya bahan per lini jasa × bahan = pemakaian rencana lini × bahan (K-23) × harga rata-rata bahan itu.
Saldo awal: saldo Rp per bahan (L2.E8.SALDO_BAHAN) dan stok per bahan (L2.E8.STOK_UNIT).

**K-26 Biaya perjalanan dinas dan uang muka dinas.**
- Biaya perjalanan dinas per lini jasa = unit dikerjakan lini × satuan perjalanan per unit × biaya perjalanan per satuan × indeks inflasi.
- Saldo uang muka dinas = jumlah biaya perjalanan dinas semua lini bulan itu × hari uang muka dinas belum dipertanggungjawabkan ÷ hari kalender. Saldo dihitung ulang tiap bulan, tanpa PPN, dan masuk "aset operasi lain engine" (K-95).

Biaya perjalanan dinas seluruhnya masuk beban pokok lini secara bruto. Bagian yang ditagihkan ulang diakui sebagai pendapatan (K-15).
Input: L3.OPS74.DINAS_UNIT_E8 (mengisi L2.E8.DINAS_UNIT), L3.OPS74.TARIF_DINAS_E8 (mengisi L2.E8.TARIF_DINAS), L3.OPS74.HARI_UM_DINAS_E8 (mengisi L2.E8.HARI_UM_DINAS). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E8.UM_DINAS.

**K-27 Subkontraktor dan biaya langsung lain.**
- Biaya subkontraktor per lini jasa = unit dikerjakan lini × biaya subkontraktor per unit × indeks inflasi.
- Biaya langsung lain per lini jasa diisi nominal per bulan dan tidak diindeks.

Input: L3.OPS74.SUBKON_UNIT_E8 (mengisi L2.E8.SUBKON_UNIT), L3.OPS74.BIAYA_LAIN_E8 (mengisi L2.E8.BIAYA_LAIN). Jangan mengisi kedua baris L2 itu.

---

## D. Persediaan, aset engine, dan biaya langsung engine langganan

### D.1 Engine langganan (E10)

**K-228 Perangkat pelanggan: persediaan, pemasangan, dan penyusutan.** Per jenis perangkat `v`:
1. Kebutuhan perangkat = jumlah atas paket dari (pelanggan baru setelah skenario semua kanal paket itu × perangkat per pelanggan baru).
2. Perangkat dijual (bundel) = kebutuhan × porsi dijual. Perangkat dipasang dan dimiliki perusahaan = kebutuhan × (1 − porsi dijual).
3. **Persediaan perangkat untuk dijual:**
   - Harga beli = (harga rupiah + harga USD × kurs bulan itu) × (1 + skenario bahan). Tidak diindeks. Di masukan ini perangkat gerbang memakai harga USD dan perangkat akses memakai harga rupiah.
   - Target stok = perangkat dijual **bulan berikut** (K-03) × hari stok perangkat ÷ hari kalender bulan itu.
   - Pembelian unit = perangkat dijual + target − stok bulan lalu; bila negatif, nol. Pembelian Rp = pembelian unit × harga beli.
   - Harga rata-rata = (saldo Rp bulan lalu + pembelian Rp) ÷ (stok bulan lalu + pembelian unit); bila penyebutnya nol, nol.
   - Beban pokok perangkat bundel = perangkat dijual × harga rata-rata.
   - Stok akhir = stok bulan lalu + pembelian unit − perangkat dijual. Saldo Rp akhir = saldo bulan lalu + pembelian Rp − beban pokok.
4. **Perangkat dipasang.** Pengadaan = perangkat dipasang × biaya perolehan per unit × (1 + skenario bahan). Pengadaan dibeli tunai, keluar di **arus kas investasi** (K-103), dan masuk dasar PPN masukan tanpa utang (K-81). Pengadaan **bukan** dari persediaan perangkat.
5. Penyusutan perangkat dipasang = nilai buku akhir bulan lalu ÷ sisa umur rata-rata (bulan). Pengadaan bulan itu baru disusutkan bulan berikutnya. Nilai buku akhir = nilai buku bulan lalu + pengadaan − penyusutan.

Penyajian:
- Pembelian perangkat Rp masuk pembelian engine (K-81, K-91).
- Beban pokok perangkat bundel dan penyusutan perangkat dipasang masuk beban pokok E10 (K-237). Penyusutan juga masuk penyusutan total (K-101).
- Nilai buku perangkat dipasang adalah aset tetap engine (K-102). Persediaan perangkat masuk persediaan (K-94).

Input: L3.OPS74.HARGA_LOKAL_E10 (mengisi L2.E10.HARGA_LOKAL), L3.OPS74.HARGA_USD_E10 (mengisi L2.E10.HARGA_USD), L3.OPS74.DIO_PERANGKAT_E10 (mengisi L2.E10.DIO_PERANGKAT), L3.OPS74.HARGA_PASANG_E10 (mengisi L2.E10.HARGA_PASANG), L3.OPS74.UMUR_PERANGKAT_E10 (mengisi L2.E10.UMUR_PERANGKAT), L1.1.KURS. Jangan mengisi kelima baris L2 itu.
Saldo awal: L2.E10.STOK_UNIT, L2.E10.SALDO_PERANGKAT, L2.E10.ASET_PERANGKAT per jenis perangkat.

**K-229 Biaya per pemakaian dan dukungan pelanggan.** Per paket:
- Biaya per pemakaian = pelanggan ditagih per paket (K-211 butir 5) × pemakaian biaya per pelanggan jenis itu × harga per satuan jenis itu × (1 + skenario bahan), dijumlah atas jenis biaya (hosting cloud, lisensi pihak ketiga, bagi hasil mitra, konektivitas). **Tidak diindeks inflasi.**
- Biaya dukungan pelanggan = pelanggan ditagih per paket × tiket per pelanggan × biaya per tiket × indeks inflasi.

Keduanya masuk beban pokok paket (K-237) dan overhead tunai E10, yaitu dasar akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
Input: L3.OPS74.PAKAI_BIAYA_E10 (mengisi L2.E10.PAKAI_BIAYA), L3.OPS74.HARGA_BIAYA_E10 (mengisi L2.E10.HARGA_BIAYA), L3.OPS74.TIKET_PER_PEL_E10 (mengisi L2.E10.TIKET_PER_PEL), L3.OPS74.BIAYA_TIKET_E10 (mengisi L2.E10.BIAYA_TIKET). Jangan mengisi keempat baris L2 itu.

**K-229a Biaya pasokan dari engine implementasi.** Biaya pasokan = volume terdistribusi × biaya pasokan per satuan.
- Di paket ini volume terdistribusi adalah **paket orientasi pelanggan perusahaan** yang dibeli dari engine implementasi, dan biaya per satuan adalah harga per paket. Keduanya diisi lapis khusus.
- Biaya pasokan tidak diindeks dan tidak terkena skenario.
- Biaya pasokan masuk beban pokok E10 (K-237) dan pembelian engine (K-81, K-91), lalu dieliminasi (K-242). Ia **tidak** masuk beban pokok per paket dan tidak masuk overhead tunai.
- Susut jaringan = volume terdistribusi − volume tertagih semua paket (K-213 butir 4); persen susut = susut ÷ volume terdistribusi (nol bila volume nol). Keduanya pos memo yang **tidak bermakna** di paket ini, karena volume paket orientasi dan volume transaksi berbeda satuan (bagian O).

Input: L3.OPS74.VOL_DISTRIBUSI_E10 (mengisi L2.E10.VOL_DISTRIBUSI), L3.OPS74.BIAYA_PASOKAN_UNIT_E10 (mengisi L2.E10.BIAYA_PASOKAN_UNIT). Jangan mengisi kedua baris L2 itu.

**K-229b Tenaga teknologi: biaya per jam, kapitalisasi, dan beban riset.**
1. Biaya SDM tenaga teknologi E10 = biaya SDM kelompok LANGSUNG seluruhnya (K-58, termasuk upah harian yang berasal dari E8, K-52) × porsi biaya bersama E10 (K-241).
2. Biaya per jam = butir 1 ÷ (jam tenaga operasi layanan + jumlah jam tenaga teknologi semua fase). Pembagi ini tidak dijaga.
3. Per fase `h`: biaya dikapitalisasi = jam fase × biaya per jam × porsi kapitalisasi fase itu.
4. Per fase `h`: beban penelitian dan pengembangan = jam fase × biaya per jam × (1 − porsi kapitalisasi). Di masukan ini hanya fase pengembangan berporsi 1; fase riset dan pemeliharaan (porsi kosong) seluruhnya menjadi beban penelitian dan pengembangan.
5. Biaya SDM operasi layanan = butir 1 − jumlah dikapitalisasi − jumlah beban penelitian dan pengembangan, yaitu jam operasi × biaya per jam. Jumlah ini menjadi pool 1 E10 (K-231).

Penyajian:
- Biaya dikapitalisasi menambah perangkat lunak dalam pengembangan (K-229c) dan keluar di **arus kas investasi** (K-103), tanpa PPN.
- Beban penelitian dan pengembangan disajikan di **pendapatan (beban) lain-lain** (K-100), bukan di beban pokok, beban penjualan, atau beban umum.
- Jam produktif per orang hanya dipakai pos memo kebutuhan orang: (jam operasi + jam fase) ÷ jam produktif.

Input: L3.OPS74.JAM_FASE_E10 (mengisi L2.E10.JAM_FASE), L3.OPS74.JAM_OPERASI_E10 (mengisi L2.E10.JAM_OPERASI), L3.OPS74.JAM_PRODUKTIF_E10 (mengisi L2.E10.JAM_PRODUKTIF), L3.OPS74.PORSI_KAPITAL_E10 (mengisi L2.E10.PORSI_KAPITAL). Jangan mengisi keempat baris L2 itu.

**K-229c Perangkat lunak dalam pengembangan, rilis, dan amortisasi.**
- Rilis ke siap pakai = (saldo perangkat lunak dalam pengembangan akhir bulan lalu + biaya dikapitalisasi bulan itu) × porsi rilis bulan itu. Di masukan ini rilis hanya di Maret (60%).
- Saldo perangkat lunak dalam pengembangan akhir = saldo bulan lalu + dikapitalisasi − rilis.
- Amortisasi = saldo perangkat lunak siap pakai **akhir bulan lalu** ÷ umur manfaat (bulan). Nilai yang dirilis bulan itu baru diamortisasi mulai bulan berikutnya.
- Saldo perangkat lunak siap pakai akhir = saldo bulan lalu + rilis − amortisasi.

Amortisasi masuk beban pokok E10 (K-237) dan penyusutan total (K-101). Kedua saldo adalah aset tetap engine di jumlah aset (K-102), bukan register aset lapis umum.
Input: L3.OPS74.PORSI_RILIS_E10 (mengisi L2.E10.PORSI_RILIS), L3.OPS74.UMUR_MANFAAT_E10 (mengisi L2.E10.UMUR_MANFAAT). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E10.ASET_PL_DEV, L2.E10.ASET_PL_SIAP.

**K-229d Garansi dan provisi kontrak merugi.**
- **Garansi.**
  - Beban garansi per paket = jumlah atas kanal dari (pendapatan lisensi + pendapatan perangkat) × tingkat klaim paket itu. Beban ini masuk beban pokok paket (K-237).
  - Klaim diselesaikan = saldo provisi garansi akhir bulan lalu × porsi diselesaikan. Kasnya keluar lewat perubahan liabilitas modal kerja.
  - Saldo provisi garansi akhir = saldo bulan lalu + beban semua paket − klaim. Saldo ini liabilitas operasi lain engine (K-96).
- **Provisi kontrak merugi.**
  - Penambahan provisi diisi rupiah pada bulan kontrak diketahui merugi (di masukan ini Februari). Seluruhnya langsung masuk beban pokok E10 (K-237), bukan beban pokok per paket.
  - Pemakaian provisi diisi rupiah (di masukan ini Maret) dan mengurangi saldo; kasnya keluar lewat perubahan liabilitas modal kerja.
  - Saldo provisi akhir = saldo bulan lalu + penambahan − pemakaian. Saldo ini liabilitas operasi lain engine (K-96), bukan provisi umum lapis umum (K-67).

Beban garansi dan penambahan provisi tidak lewat PPN, utang lain-lain, atau akrual.
Input: L3.OPS74.GARANSI_PCT_E10 (mengisi L2.E10.GARANSI_PCT), L3.OPS74.PORSI_SELESAI_GARANSI_E10 (mengisi L2.E10.PORSI_SELESAI_GARANSI), L3.OPS74.BEBAN_RUGI_KONTRAK_E10 (mengisi L2.E10.BEBAN_RUGI_KONTRAK), L3.OPS74.PAKAI_RUGI_KONTRAK_E10 (mengisi L2.E10.PAKAI_RUGI_KONTRAK). Jangan mengisi keempat baris L2 itu.
Saldo awal: L2.E10.SALDO_GARANSI, L2.E10.PROVISI_RUGI.

### D.2 Engine implementasi (E8): aset pengembangan

**K-28 Biaya pengembangan dikapitalisasi (akselerator implementasi).** Sebagian biaya SDM tidak langsung dan staf penyelia bagian E8 dikapitalisasi sebagai aset pengembangan.
- Dikapitalisasi bulan itu = (biaya SDM kelompok TIDAK_LANGSUNG + biaya SDM kelompok STAF_PABRIK, K-58) × porsi biaya bersama E8 (K-241) × porsi dikapitalisasi. Di masukan ini porsi dikapitalisasi 10% di Februari dan Maret dan kosong di Januari. Jumlah ini **dikeluarkan** dari pool 1 dan pool 2 E8 (K-29).
- Amortisasi kapitalisasi baru: tiap jumlah yang dikapitalisasi diamortisasi garis lurus sebesar jumlah itu ÷ masa amortisasi (bulan), **mulai bulan kapitalisasi itu sendiri**, selama masa amortisasinya. Bagian ini = jumlah cicilan semua kapitalisasi sejak Januari 2027 yang masanya masih berjalan. Bila masa amortisasi dikosongkan, bagian ini nol.
- Amortisasi **saldo pembuka** aset pengembangan 31 Des 2026: saldo pembuka ÷ sisa masa amortisasi saldo pembuka, cicilan tetap mulai Januari 2027, berhenti saat saldo pembuka habis. Isian sisa masa yang **kosong** berarti saldo pembuka **tidak diamortisasi** dan hanya dibawa terus (bukan memakai masa amortisasi kapitalisasi baru). Di masukan ini sisa masa kosong dan saldo pembukanya nol, jadi bagian ini nol.
- Amortisasi bulan itu = amortisasi kapitalisasi baru + amortisasi saldo pembuka.
- Saldo akhir = saldo akhir bulan lalu + dikapitalisasi − amortisasi.

Penyajian:
- Neraca: saldo aset pengembangan adalah aset tetap engine di jumlah aset (K-102), di luar modal kerja.
- Arus kas: jumlah yang dikapitalisasi disajikan sebagai pengeluaran arus kas investasi (K-103). Gajinya sendiri dibayar seperti biaya SDM lain (K-56).
- PPN: kapitalisasi biaya dalam ini **tidak** masuk dasar PPN masukan dan tidak menimbulkan utang.
- Laba rugi: amortisasi masuk beban pokok E8 **langsung** (K-37), tidak dibagi ke lini jasa, tidak lewat pool, dan tidak terkena faktor serap. Amortisasi ini termasuk penyusutan total (K-101).

Input: L3.OPS74.PORSI_KAPITAL_E8 (mengisi L2.E8.PORSI_KAPITAL), L3.OPS74.MASA_AMORT_PENGEMBANGAN_E8 (mengisi L2.E8.MASA_AMORT_PENGEMBANGAN); jangan mengisi kedua baris L2 itu. L2.E8.SISA_MASA_PENGEMBANGAN diisi langsung (kosong di masukan ini).
Saldo awal: L2.E8.SALDO_PENGEMBANGAN.

---

## E. Pool biaya, beban pokok, dan aliran antar-engine

### E.1 Engine implementasi (E8): upah langsung, pool biaya layanan, dan beban pokok

**K-29 Pool biaya layanan E8.** Sepuluh pool, **berurutan** menurut nama anggota `g` E8 (bagian P), dengan sifat dan basis alokasi ke lini jasa:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E8 × (1 − porsi dikapitalisasi, K-28) | SEMI | jam orang lini |
| 2 | Gaji staf penyelia | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E8 × (1 − porsi dikapitalisasi) | TETAP | jam orang lini |
| 3 | Penyusutan peralatan layanan | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK, K-62, K-64) × porsi biaya bersama E8 | TETAP | jam alat lini |
| 4 | Pemeliharaan dan kalibrasi peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat lini |
| 5 | Kendaraan operasional | Bagian dasar: dasar × indeks inflasi | SEMI | jam orang lini |
| 6 | Akreditasi dan lisensi layanan | Dasar × indeks inflasi | TETAP | unit dikerjakan lini |
| 7 | Utilitas operasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat lini |
| 8 | Asuransi operasi dan tanggung gugat | Dasar × indeks inflasi | TETAP | jam orang lini |
| 9 | Pelatihan dan sertifikasi personel | Dasar × indeks inflasi | TETAP | jam orang lini |
| 10 | Pemeliharaan fasilitas operasi | Dasar × indeks inflasi | TETAP | luas area lini |

Jam orang lini dan jam alat lini ada di K-22; unit dikerjakan lini di K-12; luas area per lini jasa diisi langsung. Porsi dikapitalisasi hanya mengurangi pool 1 dan 2, tidak pool 3. Pool 4 sampai 10 adalah **pool tunai E8**.
Input: L3.OPS74.POOL_PEML_ALAT_DASAR_E8 (mengisi L2.E8.POOL_PEML_ALAT_DASAR), L3.OPS74.POOL_KENDARAAN_DASAR_E8 (mengisi L2.E8.POOL_KENDARAAN_DASAR), L3.OPS74.POOL_LISENSI_DASAR_E8 (mengisi L2.E8.POOL_LISENSI_DASAR), L3.OPS74.POOL_UTIL_OPS_DASAR_E8 (mengisi L2.E8.POOL_UTIL_OPS_DASAR), L3.OPS74.POOL_ASURANSI_OPS_DASAR_E8 (mengisi L2.E8.POOL_ASURANSI_OPS_DASAR), L3.OPS74.POOL_PELATIHAN_DASAR_E8 (mengisi L2.E8.POOL_PELATIHAN_DASAR), L3.OPS74.POOL_PEML_FASILITAS_DASAR_E8 (mengisi L2.E8.POOL_PEML_FASILITAS_DASAR), L3.OPS74.LUAS_JASA_E8 (mengisi L2.E8.LUAS_JASA). Jangan mengisi kedelapan baris L2 itu. Porsi biaya bersama E8: K-241.

**K-29a Bagian pool E8 yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 7 punya tarif per jam pada harga Desember 2026, diisi langsung di engine:
- pool 4 (pemeliharaan dan kalibrasi peralatan): tarif per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lini bulan itu (K-22) × indeks inflasi;
- pool 5 (kendaraan operasional): tarif per **jam orang**; bagian mengikuti kegiatan = tarif × jumlah jam orang semua lini bulan itu (K-22) × indeks inflasi;
- pool 7 (utilitas operasi): tarif per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lini × indeks inflasi × (1 + skenario energi).

Tarif kosong berarti bagian ini nol. Ketentuannya:
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke lini jasa menurut porsi basis pool asalnya, tanpa faktor serap: jam alat lini terhadap jumlah jam alat untuk pool 4 dan 7, jam orang lini terhadap jumlah jam orang untuk pool 5. Bila jumlah basisnya nol, bagian itu nol. Ia menambah overhead per lini (K-32 butir 5).

Input: L2.E8.POOL_PEML_ALAT_TARIF, L2.E8.POOL_KENDARAAN_TARIF, L2.E8.POOL_UTIL_OPS_TARIF.

**K-30 Pemisahan variabel dan tetap E8.** Bagian variabel pool = nilai pool (untuk pool 4, 5, dan 7: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L3.OPS74.POOL_VAR_PCT_E8 (mengisi L2.E8.POOL_VAR_PCT; jangan mengisi L2.E8.POOL_VAR_PCT).

**K-31 Faktor serap dan beban kapasitas menganggur E8.**
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi peran penentu (K-21) ÷ utilisasi kapasitas normal E8).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai beban kapasitas menganggur E8 di beban pokok bulan itu, tidak dibagi ke lini jasa.

Faktor serap E8 terpisah dari faktor serap E10 (K-234).
Input: L3.OPS74.KAP_NORMAL_E8 (mengisi L2.E8.KAP_NORMAL; jangan mengisi L2.E8.KAP_NORMAL; wajib tidak nol).

**K-32 Urutan dan cara alokasi pool E8.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4, 5, dan 7 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke lini jasa menurut porsi basis lini itu terhadap jumlah basis semua lini (tabel K-29). Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu ditambahkan ke beban kapasitas menganggur.
5. Tambahkan bagian mengikuti kegiatan per lini (K-29a). Hasilnya **overhead per lini jasa**.

Tidak ada alokasi bertahap antarpool. Kontrol: jumlah overhead semua lini + beban kapasitas menganggur E8 = jumlah nilai sepuluh pool (bagian dasar) + bagian mengikuti kegiatan.

**K-33 Upah langsung per lini dan beban tenaga menganggur.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58: gaji bulanan termasuk lembur, upah harian, THR, bonus, BPJS) × porsi biaya bersama E8 (K-241) dipecah dua:
- Upah langsung terserap = biaya itu × porsi kapasitas orang terserap (K-21). Dibagi ke lini jasa menurut porsi jam orang lini (K-22) terhadap jumlah jam orang semua lini.
- **Beban tenaga menganggur** = biaya itu × (1 − porsi kapasitas orang terserap). Dibebankan langsung ke beban pokok bulan itu, tidak dibagi ke lini jasa.

Upah langsung tidak terkena faktor serap overhead (K-31). Upah harian sendiri dihitung di K-52.

**K-36 Varians biaya layanan E8.** Varians = biaya layanan menurut buku besar − jumlah biaya menurut kartu biaya per lini, **hanya** di bulan berstatus AKTUAL; nol di bulan BP.
Input: L2.E8.BIAYA_GL, L2.E8.BIAYA_KARTU (pembanding aktual; kosong).

**K-37 Beban pokok E8.** Beban pokok per lini jasa terdiri atas:
- jumlah biaya bahan semua bahan (K-25);
- upah langsung per lini (K-33);
- biaya perjalanan dinas (K-26, bruto);
- biaya subkontraktor dan biaya langsung lain (K-27);
- overhead per lini jasa (K-32).

Beban pokok E8 = jumlah beban pokok semua lini jasa + beban kapasitas menganggur E8 (K-31) + beban tenaga menganggur (K-33) + amortisasi aset pengembangan (K-28) + varians (nol, K-36).

Jasa tidak bersediaan: seluruh biaya layanan dibebankan pada bulan terjadinya. Yang tersisa di neraca hanya persediaan bahan (K-25) dan aset pengembangan (K-28). Kontrol: jumlah upah langsung semua lini + beban tenaga menganggur = biaya SDM kelompok LANGSUNG × porsi biaya bersama E8. Beban pokok di laporan dibentuk di K-242.

### E.2 Engine langganan (E10): kapasitas, pool layanan, dan beban pokok

**K-230 Kapasitas segmen dan utilisasi penentu.** Per segmen kapasitas `w` (dua kluster server):
- Beban segmen = jumlah atas paket dari (pelanggan ditagih per paket × beban kapasitas per pelanggan paket × porsi beban paket di segmen itu).
- Utilisasi segmen = beban segmen ÷ kapasitas segmen bulan itu; bila kapasitas kosong, nol.
- Utilisasi penentu E10 = utilisasi segmen **tertinggi**. Segmen penentu (memo) adalah segmen dengan utilisasi itu.
- Cek kapasitas (memo) = kapasitas − beban, bila negatif.

Input: L3.OPS74.MUATAN_PEL_E10 (mengisi L2.E10.MUATAN_PEL), L3.OPS74.PORSI_SEGMEN_E10 (mengisi L2.E10.PORSI_SEGMEN), L3.OPS74.KAP_JARINGAN_E10 (mengisi L2.E10.KAP_JARINGAN). Jangan mengisi ketiga baris L2 itu.

**K-231 Pool biaya layanan E10.** Delapan pool, **berurutan** menurut nama anggota `g` E10 (bagian P):

| No | Pool | Isi | Sifat | Basis alokasi ke paket |
|---|---|---|---|---|
| 1 | Biaya SDM operasi layanan | Jam operasi × biaya per jam (K-229b butir 5) | SEMI | jam tenaga layanan |
| 2 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E10 | SEMI | jam tenaga layanan |
| 3 | Gaji staf layanan | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E10 | TETAP | jam tenaga layanan |
| 4 | Penyusutan fasilitas layanan | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK) × porsi biaya bersama E10 | TETAP | jam server |
| 5 | Pusat data dan kolokasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam server |
| 6 | Keamanan siber dan kepatuhan | Dasar × indeks inflasi | TETAP | jam tenaga layanan |
| 7 | Pemeliharaan platform dan jaringan | Bagian dasar: dasar × indeks inflasi | SEMI | pelanggan ditagih |
| 8 | Asuransi layanan dan tanggung gugat | Dasar × indeks inflasi | TETAP | jam server |

Basis per paket:
- jam tenaga layanan per paket (diisi);
- jam server per paket (diisi per bulan);
- pelanggan ditagih per paket (K-211 butir 5).

Luas fasilitas per paket diisi tetapi tidak dipakai pool mana pun. Pool 2 dan 3 E10 tidak dikurangi kapitalisasi E8 (K-28); porsi dikapitalisasi E8 hanya mengurangi pool 1 dan 2 E8. Pool 5 sampai 8 adalah **pool tunai E10**. Jumlahnya (bagian dasar + bagian mengikuti kegiatan, K-232), ditambah biaya per pemakaian dan biaya dukungan (K-229), menjadi overhead tunai E10 (K-66, K-81, K-92).
Input: L3.OPS74.POOL_PUSAT_DATA_DASAR_E10 (mengisi L2.E10.POOL_PUSAT_DATA_DASAR), L3.OPS74.POOL_KEAMANAN_DASAR_E10 (mengisi L2.E10.POOL_KEAMANAN_DASAR), L3.OPS74.POOL_PEML_PLATFORM_DASAR_E10 (mengisi L2.E10.POOL_PEML_PLATFORM_DASAR), L3.OPS74.POOL_ASURANSI_DASAR_E10 (mengisi L2.E10.POOL_ASURANSI_DASAR), L3.OPS74.JAM_ORANG_PLAN_E10 (mengisi L2.E10.JAM_ORANG_PLAN), L3.OPS74.JAM_MESIN_PLAN_E10 (mengisi L2.E10.JAM_MESIN_PLAN), L3.OPS74.LUAS_PLAN_E10 (mengisi L2.E10.LUAS_PLAN). Jangan mengisi ketujuh baris L2 itu. Porsi biaya bersama E10: K-241.

**K-232 Bagian pool E10 yang mengikuti kegiatan (tarif pool).** Pool 5 dan 7 punya tarif pada harga Desember 2026, diisi langsung di engine:
- Pool 5 (pusat data), bagian mengikuti kegiatan = tarif per jam server × jumlah jam server semua paket × indeks inflasi × (1 + skenario energi).
- Pool 7 (pemeliharaan platform), bagian mengikuti kegiatan = tarif per pelanggan × jumlah pelanggan ditagih semua paket × indeks inflasi.

Tarif kosong berarti bagian ini nol. Ketentuannya:
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan; jumlah ini yang dibayar.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap, faktor serap, dan alokasi (K-233 sampai K-235).
- Bagian mengikuti kegiatan dibebankan **langsung** ke paket tanpa faktor serap: pool 5 menurut porsi jam server paket, pool 7 menurut porsi pelanggan ditagih paket. Bila jumlah basisnya nol, bagian itu nol.

Input: L2.E10.POOL_PUSAT_DATA_TARIF, L2.E10.POOL_PEML_PLATFORM_TARIF.

**K-233 Pemisahan variabel dan tetap E10.** Bagian variabel pool = nilai pool (pool 5 dan 7: bagian dasar saja) × porsi variabel pool itu; sisanya tetap. Di masukan ini porsi variabel diisi untuk pool 1, 2, 5, dan 7. Pool tanpa porsi variabel seluruhnya tetap.
Input: L3.OPS74.POOL_VAR_PCT_E10 (mengisi L2.E10.POOL_VAR_PCT; jangan mengisi L2.E10.POOL_VAR_PCT).

**K-234 Faktor serap dan beban kapasitas menganggur E10.**
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu E10 (K-230) ÷ utilisasi kapasitas normal E10).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap (jumlah bagian tetap − jumlah yang diserap) menjadi beban kapasitas menganggur E10 di beban pokok bulan itu, tidak dibebankan ke paket.

Faktor serap E10 terpisah dari faktor serap E8. Dasarnya beban kapasitas kluster (pelanggan), bukan jam orang.
Input: L3.OPS74.KAP_NORMAL_E10 (mengisi L2.E10.KAP_NORMAL; jangan mengisi L2.E10.KAP_NORMAL; wajib tidak nol).

**K-235 Alokasi pool E10 ke paket.**
1. Kumpulkan delapan pool (K-231; pool 5 dan 7 bagian dasar saja).
2. Pecah tiap pool (K-233), lalu hitung faktor serap (K-234).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke paket menurut porsi basis paket itu terhadap jumlah basis semua paket. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu ditambahkan ke beban kapasitas menganggur.
4. Tambahkan bagian mengikuti kegiatan per paket (K-232). Hasilnya adalah **overhead per paket**.

Kontrol: jumlah overhead semua paket + beban kapasitas menganggur E10 = jumlah nilai delapan pool (bagian dasar) + bagian mengikuti kegiatan.

**K-236 Varians beban pokok E10.** Varians = beban pokok menurut buku besar − jumlah beban pokok menurut kartu biaya per paket, **hanya** di bulan berstatus AKTUAL; nol di bulan BP.
Input: L2.E10.BIAYA_GL, L2.E10.BIAYA_KARTU (pembanding aktual; kosong).

**K-237 Beban pokok E10.**
- Beban pokok langsung per paket = biaya per pemakaian + biaya dukungan (K-229) + overhead per paket (K-235) + pungutan regulator (K-224) + beban garansi (K-229d).
- Beban pokok E10 = jumlah beban pokok langsung semua paket
  - \+ beban pokok perangkat bundel (K-228 butir 3)
  - \+ biaya pasokan dari engine implementasi (K-229a)
  - \+ amortisasi perangkat lunak (K-229c)
  - \+ penyusutan perangkat dipasang (K-228 butir 5)
  - \+ beban kapasitas menganggur E10 (K-234)
  - \+ varians (K-236)
  - \+ penambahan provisi kontrak merugi (K-229d).

Beban penelitian dan pengembangan, amortisasi komisi, dan komisi perpanjangan **tidak** masuk beban pokok (K-229b, K-223). Beban pokok di laporan dibentuk di K-242.

### E.3 Aliran antar-engine dan lingkup

**K-240 Lingkup kanal.** Lapis umum memakai keenam kanal dengan urutan `langganan perusahaan`, `langganan usaha kecil dan menengah`, `lisensi perpetual`, `pemeliharaan dan dukungan berulang`, `implementasi dan kustomisasi`, `dukungan berbayar berbasis jam`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, hari piutang, porsi kena PPN, komisi lapis umum, pengiriman, listing, dan uang muka pelanggan lapis umum.
- E10 hanya mengisi empat kanal pertama; E8 hanya mengisi dua kanal terakhir. Kedua engine mendaftar keenam kanal, tetapi kanal milik engine lain kosong (cek kepemilikan kanal, memo, nol).
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, unit terjual untuk pengiriman) = angka E10 kanal itu + angka E8 kanal itu. Dasar piutang dan dasar PPN adalah dua angka yang berbeda di kedua engine (E8: K-19 butir 6 dan 7; E10: K-222).
- "Unit terjual" untuk pengiriman: pelanggan ditagih E10 (K-211 butir 4) atau unit ditagih E8 (K-12 butir 3).

**K-241 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E10 dan E8 (masukan: 0,55 dan 0,45; jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- E10: LANGSUNG ke tenaga teknologi (K-229b), lalu ke kapitalisasi, beban penelitian dan pengembangan, dan pool 1; TIDAK_LANGSUNG ke pool 2; STAF_PABRIK ke pool 3; penyusutan PABRIK ke pool 4 (K-231).
- E8: LANGSUNG ke upah langsung per lini dan beban tenaga menganggur (K-33); TIDAK_LANGSUNG dan STAF_PABRIK ke kapitalisasi pengembangan (K-28) dan pool 1 dan 2; penyusutan PABRIK ke pool 3 (K-29).

Hal yang perlu diperhatikan:
- Biaya SDM LANGSUNG memuat upah harian yang berasal dari E8 (K-52), jadi 55% upah itu ikut dipikul E10.
- Jumlah orang LANGSUNG dibagi ke peran E8 dengan porsi peran (K-10), bukan dengan porsi biaya bersama.
- Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali, dan cek biaya bersama (memo) tidak nol.

Input: L3.OPS74.PORSI_BERSAMA_E10 (mengisi L2.E10.PORSI_BERSAMA), L3.OPS74.PORSI_BERSAMA_E8 (mengisi L2.E8.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-242 Penjualan internal, pendapatan sampingan, dan eliminasi.** Sebagian paket implementasi E8 (20% di kanal `implementasi dan kustomisasi`) adalah orientasi pelanggan perusahaan yang dibeli oleh engine langganan.
- Penjualan internal = jumlah atas kanal dari (pendapatan neto kanal E8 × porsi penjualan internal E8 kanal itu) + jumlah yang sama untuk E10. Porsi E10 kosong di masukan ini.
- Di sisi E10, orientasi itu dicatat sebagai biaya pasokan (K-229a). Di masukan ini biaya pasokan dibuat **sama persis** dengan penjualan internal setiap bulan lewat isian, bukan lewat rumus.

Eliminasi di lapis umum (sekali):
- Pendapatan bersih = jumlah pendapatan neto semua kanal kedua engine + pendapatan sampingan (penagihan ulang biaya perjalanan E8, K-15) − penjualan internal.
- Beban pokok = beban pokok E10 + beban pokok E8 − penjualan internal.
- Dasar piutang dan dasar PPN keluaran setiap kanal (di E8 termasuk uang muka kontrak diterima) sudah dikalikan (1 − porsi penjualan internal kanal itu) di engine pemiliknya (K-19, K-222).
- Pembelian bersih untuk PPN masukan dan utang usaha bahan = pembelian bahan E8 + pembelian perangkat E10 + biaya pasokan E10 − penjualan internal (K-81, K-91).

Karena biaya pasokan sama dengan penjualan internal, pembelian bersih = pembelian bahan E8 + pembelian perangkat E10. Bila keduanya tidak sama, selisihnya ikut menjadi pembelian bersih (boleh negatif) yang dikenai PPN masukan dan utang usaha bahan. Komisi lapis umum (K-41) memakai pendapatan neto kanal **sebelum** eliminasi. Aset kontrak dan liabilitas kontrak E8 (K-19) dihitung dari pendapatan neto sebelum eliminasi.
Input: L3.OPS74.PORSI_INTERNAL_E8 (mengisi L2.E8.PORSI_INTERNAL), L3.OPS74.PORSI_INTERNAL_E10 (mengisi L2.E10.PORSI_INTERNAL; kosong). Jangan mengisi kedua baris L2 itu.

**K-243 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E10 dan E8:

| Angka di lapis umum | E10 | E8 |
|---|---|---|
| Pendapatan neto per kanal | K-216 | K-16 |
| Pendapatan sampingan tunai | nol | penagihan ulang biaya perjalanan (K-15) |
| Penjualan internal (K-242) | nol | kanal `implementasi dan kustomisasi` × 20% |
| Beban pokok | K-237 | K-37 |
| Beban penjualan engine (K-44) | amortisasi komisi + komisi perpanjangan | beban penjualan khusus |
| Bagian beban penjualan engine tanpa PPN dan utang | amortisasi komisi | nol |
| Overhead tunai (K-66, K-81, K-92) | pool 5–8 termasuk bagian mengikuti kegiatan + biaya per pemakaian + biaya dukungan | pool 4–10 termasuk bagian mengikuti kegiatan + perjalanan dinas + subkontraktor + biaya langsung lain |
| Pembelian (K-81, K-91) | pembelian perangkat Rp + biaya pasokan | pembelian bahan Rp |
| Dasar PPN masukan engine tanpa utang (K-81) | pengadaan perangkat dipasang | nol |
| Persediaan (K-94) | perangkat untuk dijual | bahan |
| Aset operasi lain (K-95) | pendapatan belum ditagih + aset kontrak bundel + aset biaya memperoleh kontrak | aset kontrak + uang muka dinas |
| Liabilitas operasi lain (K-96) | saldo prabayar + aktivasi ditangguhkan + utang pungutan + provisi garansi + provisi kontrak merugi | liabilitas kontrak |
| Upah harian kelompok LANGSUNG (K-52) | nol | upah harian |
| Aset tetap engine (K-102) | perangkat lunak dalam pengembangan + siap pakai + perangkat dipasang | aset pengembangan |
| Belanja aset tetap engine (K-103) | biaya dikapitalisasi + pengadaan perangkat dipasang | biaya pengembangan dikapitalisasi |
| Penyusutan engine (K-101) | amortisasi perangkat lunak + penyusutan perangkat dipasang | amortisasi aset pengembangan |
| Pendapatan (beban) lain-lain engine (K-100) | − beban penelitian dan pengembangan | nol |
| Kebutuhan orang dan pekerja harian (memo) | (jam operasi + jam fase) ÷ jam produktif; nol | jam dibutuhkan ÷ jam per orang per peran; pekerja harian |

Pos ekspor lain (beban keuangan engine, investasi, pendapatan investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, pelepasan aset engine) nol di kedua engine.
