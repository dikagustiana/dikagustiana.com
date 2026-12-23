## B. Penjualan dan pendapatan (engine E3)

**K-10 Umpan gabungan dan volume jual.** Volume jual tidak diisi langsung, tetapi diturunkan dari umpan yang diolah unit proses utama:
- Kapasitas unit proses utama bulan itu = jam tersedia unit itu (K-20, sudah dikurangi waktu henti termasuk turnaround) × kapasitas per jam (180 ton per jam).
- **Umpan gabungan diolah** = kapasitas unit proses utama × faktor operasi bulan itu (Januari 0,92, Februari 0,80, Maret 0,90) − umpan pelanggan jasa olah bulan itu (volume jasa olah yang diisi untuk produk `jasa olah umpan pelanggan`: 25.000 / 15.000 / 25.000 ton). Pos rinci L3.PRD80.UMPAN_OLAH. Angka ini tidak dibatasi oleh stok atau pembelian umpan (K-24).
- Produk **gabungan** adalah produk yang ditandai 1 sebagai produk gabungan dari umpan bersama: produk ringan, produk tengah, produk berat. Hasil total produk gabungan = jumlah hasil persen ketiganya (30% + 40% + 22% = 0,92). Sisa 8% umpan menjadi produk ikutan (K-23a) dan susut serta suar bakar (memo).
- Volume dasar produk gabungan = umpan gabungan diolah × hasil persen produk itu. Volume dasar produk **bukan** gabungan (pupuk urea dan jasa olah) = volume yang diisi per bulan untuk produk itu (urea 25.000 / 11.500 / 24.000 ton; jasa olah sama dengan umpan pelanggan di atas).
- Volume jual per produk × kanal = volume dasar × porsi kanal produk itu × (1 + skenario volume). Porsi kanal: produk ringan dan produk berat 100% pembeli komersial; produk tengah 60% pembeli komersial dan 40% pemerintah penugasan; pupuk urea 30% pembeli komersial dan 70% pemerintah penugasan; jasa olah 100% pelanggan jasa olah. Pasangan tanpa porsi bervolume nol.
- Jadi volume **jual** bulan itu mengikuti umpan bulan itu, sedangkan volume **produksi** mengikuti rencana barang jadi (K-23): keduanya tidak sama.

Kuota penugasan dan stok wajib hanya dipakai cek (O.1), tidak membatasi volume.
Input: L3.PRD80.FAKTOR_OPERASI, L3.PRD80.TARGET_LAIN, L3.PRD80.GABUNGAN, L3.PRD80.HASIL_PCT, L3.PRD80.SHARE_KANAL (lewat volume dasar mengisi L2.E3.VOL_JUAL; jangan mengisi L2.E3.VOL_JUAL), L3.PRD80.KAP_JAM_PROSES (lewat K-20), L3.PRD80.KUOTA_PENUGASAN, L3.PRD80.STOK_WAJIB (cek).

**K-11 Harga kanal pembeli komersial, potongan volume, dan klaim mutu.** Harga realisasi komersial per ton (semua produk) = (harga acuan USD bulan itu + premi USD produk) × kurs bulan itu (16.200 / 16.300 / 16.250) × (1 + penyesuaian harga sementara ke harga akhir; −1% untuk ketiga produk kilang, kosong untuk urea). Harga ini tidak diindeks; skenario harga dikalikan sesudahnya seperti harga jual lain. Jasa olah tidak punya harga acuan (harga komersialnya nol, tanpa volume).
- Potongan volume (persen pendapatan kotor kanal komersial): produk tengah 1%, produk berat 1,5%.
- Klaim mutu (persen pendapatan kotor kanal komersial, bukan dari pendapatan sesudah potongan): produk ringan 0,1%, produk berat 0,3%.

Input: L3.PRD80.HARGA_ACUAN_USD, L3.PRD80.PREMI_USD, L3.PRD80.PENYESUAIAN_HARGA (mengisi L2.E3.HARGA kanal pembeli komersial), L3.PRD80.DISKON_VOLUME (mengisi L2.E3.DISKON_PCT kanal pembeli komersial), L3.PRD80.KLAIM_MUTU (mengisi L2.E3.KLAIM_PCT kanal pembeli komersial), L1.1.KURS. Jangan mengisi sel L2.E3.HARGA, L2.E3.DISKON_PCT, dan L2.E3.KLAIM_PCT yang diisi lapis khusus.

**K-12 Harga kanal pemerintah penugasan dan klaim subsidi.** Hanya produk yang punya harga eceran tertinggi (HET) diisi: produk tengah (9.000.000 per ton) dan pupuk urea (2.250.000 per ton).
- Klaim subsidi per ton = max(0; biaya rata-rata per unit barang jadi produk itu **bulan itu** (K-35) × (1 + margin subsidi; tengah 5%, urea 10%) − HET). Karena itu harga kanal pemerintah baru dapat dihitung sesudah biaya produksi bulan itu selesai; biaya produksi sendiri tidak bergantung pada harga kanal pemerintah. Pos rinci L3.PRD80.SUBSIDI_TON.
- Harga kanal pemerintah per ton = HET + klaim subsidi per ton. Produk tanpa HET berharga nol di kanal itu (dan memang tanpa volume).
- Koreksi verifikasi (porsi klaim yang tidak disahkan, 2%) dicatat sebagai **klaim pelanggan** kanal pemerintah: persen klaim = koreksi verifikasi × (klaim subsidi per ton ÷ harga kanal pemerintah), nol bila harga itu nol. Jadi klaim Rp = 2% × klaim subsidi per ton × volume jual kanal pemerintah. Tidak ada potongan di kanal ini.
- Pendapatan subsidi (memo FSLI) = klaim subsidi per ton × volume kanal pemerintah − klaim kanal pemerintah. Angka ini sudah **termasuk** di pendapatan neto kanal pemerintah dan tidak ditambahkan lagi.

Input: L3.PRD80.HET, L3.PRD80.MARGIN_SUBSIDI (mengisi L2.E3.HARGA kanal pemerintah penugasan), L3.PRD80.KOREKSI_VERIF (mengisi L2.E3.KLAIM_PCT kanal pemerintah penugasan).

**K-13 Jasa olah.** Harga jasa olah di kanal pelanggan jasa olah = tarif olah per ton umpan pelanggan (950.000), tidak diindeks; volume = umpan pelanggan (K-10). Umpan milik pelanggan **tidak** dibeli dan tidak dicatat sebagai bahan (K-24); jasa olah tetap menanggung bahan kimia, energi, jam unit, dan overhead (K-22, K-28, K-32), dan diperlakukan sebagai "produk" dengan persediaan nol.
Input: L3.PRD80.TARIF_OLAH (mengisi L2.E3.HARGA produk jasa olah di kanal pelanggan jasa olah).

**K-14 Retur dan pendapatan neto.** Tidak ada retur (persen retur kosong). Pendapatan kotor = volume jual × harga × (1 + skenario harga). Pendapatan neto per produk × kanal = kotor − potongan − klaim − retur (pos rinci L2.E3.PDPT_NETO). Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang dan PPN keluaran.
Input: L2.E3.RETUR_PCT (kosong), L2.E3.HARGA, L2.E3.DISKON_PCT, L2.E3.KLAIM_PCT (sel yang tidak diisi lapis khusus kosong).

**K-15 Penjualan produk ikutan.** Dua produk ikutan: belerang dan gas sisa terjual (ton), terbentuk di unit proses utama (K-23a) dan dijual dari persediaannya (K-23b). Pendapatan = ton terjual × harga jual produk ikutan bulan itu × (1 + skenario harga) (belerang 2,40 / 2,45 / 2,50 juta; gas sisa 3,8 juta per ton), disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal).
Beban penjualan produk ikutan = pendapatan produk ikutan × persen biaya penyelesaian dan penjualan (belerang 8%, gas sisa 4%). Beban ini disajikan di beban penjualan sebagai beban penjualan khusus engine (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L3.PRD80.HARGA_IKUT (mengisi L2.E3.HARGA_IKUTAN), L3.PRD80.BIAYA_JUAL_IKUT (mengisi L2.E3.BIAYA_IKUTAN_PCT). Jangan mengisi L2.E3.HARGA_IKUTAN dan L2.E3.BIAYA_IKUTAN_PCT.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan produk ikutan. Tidak ada kanal internal (porsi penjualan internal kosong), jadi tidak ada eliminasi.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai bisnis ini.** Kontrak menurut progres, royalti dan iuran, cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi (uji nilai realisasi neto lapis khusus hanya memo, O.1), kemasan beredar dan jaminannya, refraksi bahan, selisih pemakaian bahan, tarif borongan, upah harian, dan shift tambahan: semuanya netral karena inputnya kosong. **Dipakai** di paket ini: tanda "produk tidak melalui tahap" (K-21), produk ikutan (K-23a), olah ulang (K-24), harga bahan dalam USD (K-25), beban penjualan khusus engine (K-19), aset tetap yang dikelola engine (K-39), provisi yang dikelola engine (K-39a), dan hak ambil-atau-bayar bahan (K-39b).
Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.REFAKSI_PCT, L2.E3.SELISIH_PAKAI, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR, L2.E3.HC_HARIAN.
Saldo awal (nol): L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

**K-19 Beban distribusi (beban penjualan khusus engine).** Beban distribusi per kanal = ongkos pengantongan dan angkut per ton kanal itu × volume jual kanal itu (semua produk, ton, sesudah skenario volume): pembeli komersial 150.000, pemerintah penugasan 400.000 per ton; pelanggan jasa olah tanpa ongkos. Tidak diindeks. Pos rinci L3.PRD80.BEBAN_DIST. Beban ini masuk beban penjualan khusus engine (K-44) bersama beban penjualan produk ikutan (K-15), kena PPN masukan dan masuk utang lain-lain (K-81, K-92), tetapi tidak masuk akrual (K-66). Ongkos kirim lapis umum (K-40) kosong, jadi distribusi hanya lewat pos ini.
Input: L3.PRD80.ONGKOS_DIST (mengisi L2.E3.BEBAN_JUAL_LAIN; jangan mengisi L2.E3.BEBAN_JUAL_LAIN).

---

## C. Kapasitas, rute, rendemen, dan rencana produksi

**K-20 Jam tersedia dan kapasitas unit.** Tiga unit (tahap): unit proses utama, blending dan tangki penerima, unit amonia dan urea. Jam tersedia per unit = hari kerja (K-05; hari libur 0, jadi sama dengan hari kalender) × giliran per hari (3) × jam per giliran (8) × jumlah lini (1) × (1 − waktu henti total unit itu).
- Waktu henti total unit = waktu henti di luar turnaround unit itu (unit utama 3%, blending 2%, unit pupuk 4%) + hari henti turnaround bulan itu ÷ hari kalender bulan itu. Hari henti turnaround (Februari 10 hari) berlaku untuk **ketiga** unit, tidak hanya unit utama: henti total Februari = 3% + 10/28, 2% + 10/28, 4% + 10/28.
- Kapasitas unit per bulan = jam tersedia × kapasitas per jam unit itu (180 / 300 / 40 ton per jam); dipakai umpan gabungan (K-10) untuk unit utama, selebihnya hanya cek kapasitas.
- Kebutuhan operator unit (memo) = operator per lini per giliran × lini × giliran (12 / 5 / 8 × 3).

Input: L3.PRD80.LINI_PROSES, L3.PRD80.SHIFT_PROSES, L3.PRD80.JAM_SHIFT_PROSES, L3.PRD80.HENTI_LAIN, L3.PRD80.HARI_HENTI_TA, L3.PRD80.KAP_JAM_PROSES, L3.PRD80.ORANG_LINI (masing-masing mengisi L2.E3.LINI, L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.HENTI_PCT, L2.E3.KAP_JAM, L2.E3.ORANG_PER_LINI; jangan mengisi sel engine itu).

**K-21 Rute produk, alur massa, dan rendemen.** Urutan unit dari hulu ke hilir: unit proses utama → blending dan tangki penerima → unit amonia dan urea. Tahap yang tidak dilalui ditandai YA:
- produk ringan, tengah, berat, dan jasa olah melalui unit utama lalu blending; **tidak** melalui unit amonia dan urea;
- pupuk urea melalui blending lalu unit amonia dan urea; **tidak** melalui unit proses utama (gas umpan masuk lewat blending dan tangki penerima, lalu diolah di unit pupuk).

Di tahap yang tidak dilalui: rendemen efektif 1 dan unit masuk tahap itu nol (jadi jam, energi, dan produk ikutan tahap itu nol untuk produk tersebut). Rendemen efektif tahap yang dilalui:
- unit proses utama: produk gabungan = hasil total produk gabungan (0,92), sama untuk ketiganya; produk bukan gabungan (jasa olah) = 1;
- blending dan tangki penerima: diisi langsung di engine (0,997 untuk ketiga produk kilang; 1 untuk urea dan jasa olah);
- unit amonia dan urea: porsi pemakaian unit utama + (1 − porsi itu) × rendemen unit pupuk (0,98). Porsi pemakaian unit utama kosong untuk urea, jadi rendemen urea 0,98; produk lain berporsi 1 (rendemen 1, dan memang tidak melalui unit ini).

Unit masuk tahap s = volume produksi (K-23) ÷ hasil kali rendemen efektif semua tahap dari s sampai tahap terakhir (termasuk s; tahap yang tidak dilalui ikut bernilai 1), lalu nol bila tahap itu tidak dilalui. Unit keluar tahap = unit masuk × rendemen efektif. **Input produksi** produk = volume produksi ÷ hasil kali rendemen efektif ketiga tahap (untuk produk kilang dan jasa olah = unit masuk unit utama; untuk urea = unit masuk blending, karena rendemen unit utama urea dianggap 1). Pos rinci L2.E3.INPUT_STASIUN.
Selisih 1 − rendemen − porsi produk ikutan di unit utama (8% − porsi ikutan) adalah susut dan suar bakar (memo).
Input: L2.E3.TIDAK_LEWAT, L3.PRD80.GABUNGAN, L3.PRD80.HASIL_PCT (lewat rendemen unit utama), L3.PRD80.PORSI_UTAMA, L3.PRD80.REND_PUPUK (lewat rendemen unit pupuk) (keduanya mengisi L2.E3.REND_PCT unitnya; jangan mengisi sel itu), L2.E3.REND_PCT (diisi langsung hanya untuk blending dan tangki penerima).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari unit **masuk** tahap × jam mesin per unit masuk. Jam mesin per unit masuk:
- unit proses utama = jam dasar per ton umpan (0,005555555556) × bobot unit utama produk (K-24): produk kilang menurut bobot nilai jual relatifnya, jasa olah 1, urea 0;
- blending dan tangki penerima = 0,003333333333 jam per ton, diisi langsung untuk kelima produk;
- unit amonia dan urea = jam dasar per ton masuk (0,025) × (1 − porsi pemakaian unit utama): urea 0,025, produk lain 0.

Jam orang dihitung dengan cara yang sama: jam orang dasar unit utama 0,06 dan unit pupuk 0,2 per ton (dengan pengali yang sama), blending 0,015 per ton diisi langsung. Utilisasi tahap = jam mesin ÷ jam tersedia (K-20); nol bila jam tersedia nol. Utilisasi penentu = utilisasi tertinggi; di masukan ini unit proses utama menjadi penentu di ketiga bulan (Januari 0,877, Februari 0,820, Maret 0,906). Jam mesin dan jam orang **per produk** = jumlah atas ketiga tahap.
Input: L3.PRD80.JAM_DASAR_UTAMA, L3.PRD80.JAM_DASAR_PUPUK (mengisi L2.E3.JAM_MESIN_UNIT unitnya), L3.PRD80.ORANG_DASAR_UTAMA, L3.PRD80.ORANG_DASAR_PUPUK (mengisi L2.E3.JAM_ORANG_UNIT unitnya), L2.E3.JAM_MESIN_UNIT, L2.E3.JAM_ORANG_UNIT (diisi langsung hanya untuk blending dan tangki penerima).

**K-22a Shift tambahan.** Tidak ada shift cadangan (operasi sudah tiga giliran 24 jam), jadi shift tambahan dan biayanya nol, dan jam tersedia tidak bertambah walaupun jam mesin melebihinya.

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (ton) = volume jual produk bulan berikut (semua kanal, K-03) × hari stok produk ÷ hari kalender **bulan itu** (hari stok turun di Februari, lihat masukan). Unit dihapus (susut penyimpanan tangki dan gudang) = stok barang jadi awal bulan × persen susut. Volume produksi = volume jual + target stok akhir + unit dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus. Jasa olah tidak punya stok (hari stok dan saldo awal kosong), jadi volume produksinya sama dengan volume jualnya.
Input: L3.PRD80.DIO_PRODUK (mengisi L2.E3.DIO_JADI), L3.PRD80.SUSUT_TANGKI (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk (ton) per produk = ton masuk unit proses utama × porsi produk ikutan itu terhadap umpan unit utama: belerang 0,3% (ringan), 0,6% (tengah), 1,5% (berat); gas sisa terjual 3% untuk ketiganya. Urea dan jasa olah tidak menghasilkan produk ikutan.
Nilai realisasi neto (NRV) per ton produk ikutan = harga jual produk ikutan bulan itu × (1 + skenario harga) × (1 − persen biaya penyelesaian dan penjualan).
Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan produk ikutan = ton terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi produk asalnya (kredit produk ikutan, per produk menurut ton ikutan asal produk itu).
Input: L3.PRD80.KOEF_IKUT (mengisi L2.E3.KOEF_IKUTAN unit utama; jangan mengisi L2.E3.KOEF_IKUTAN), L3.PRD80.HARGA_IKUT, L3.PRD80.BIAYA_JUAL_IKUT.

**K-23b Persediaan dan penjualan produk ikutan.** Per produk ikutan: target stok akhir (ton) = ton terbentuk bulan berikut (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu (belerang 20 hari; gas sisa kosong, jadi target nol dan seluruh gas sisa terbentuk terjual bulan itu). Ton terjual = max(0; stok awal + terbentuk − target). Stok akhir = stok awal + terbentuk − terjual.
Rata-rata tertimbang bulanan: nilai rata-rata per ton = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + ton terbentuk); nol bila pembaginya nol. Beban pokok produk ikutan = ton terjual × nilai rata-rata (masuk beban pokok penjualan, K-37). Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan. Pendapatannya (K-15) memakai harga jual penuh, bukan NRV.
Input: L3.PRD80.DIO_IKUT (mengisi L2.E3.DIO_IKUTAN; jangan mengisi L2.E3.DIO_IKUTAN).
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

---

## D. Bahan dan energi

**K-24 Biaya gabungan: bobot nilai jual relatif, dan pemakaian bahan.** Biaya umpan, energi, dan jam unit utama dibagi ke produk kilang menurut nilai jual relatif di titik pisah:
- NRV di titik pisah per ton = harga realisasi komersial (K-11) × (1 + skenario harga) − biaya olah lanjut setelah titik pisah per ton (ringan 400.000, tengah 250.000, berat 100.000).
- **Umpan masuk unit** per produk gabungan = input produksi produk itu (K-21), yaitu ton masuk unit proses utama menurut rencana produksi bulan itu, **sebelum** dikurangi porsi olah ulang. Jadi bobot memakai ton masuk menurut volume produksi, bukan hasil persen dan bukan umpan gabungan diolah (K-10).
- Nilai jual relatif bulan itu = jumlah atas ketiga produk gabungan dari umpan masuk unit × NRV di titik pisah (Rp). Rata-rata NRV tertimbang = nilai jual relatif itu ÷ jumlah umpan masuk unit ketiga produk gabungan.
- **Bobot nilai jual relatif** produk gabungan = NRV di titik pisah produk itu ÷ rata-rata NRV tertimbang tersebut (nol bila nilai jual relatif nol); produk bukan gabungan (urea, jasa olah) berbobot 1. Bobot ini relatif terhadap massa: jumlah umpan masuk unit × bobot atas ketiga produk = jumlah umpan masuk unit ketiganya, sehingga pembagian menurut nilai tidak menambah atau mengurangi jumlah ton umpan sebelum faktor olah ulang di bawah. Bobot dihitung ulang tiap bulan dan ikut berubah bila bauran produksi berubah. Pos rinci L3.PRD80.BOBOT_RSV.
- Urutan hitung: volume jual (K-10), rencana produksi (K-23), dan input produksi (K-21) selesai dulu; ketiganya tidak bergantung pada bobot. Sesudah itu baru bobot, lalu jam (K-22), pemakaian umpan, dan energi (K-28).
- **Bobot unit utama** = porsi pemakaian unit utama × bobot nilai jual relatif (produk kilang = bobotnya; jasa olah 1; urea 0). Dipakai jam dan energi unit utama (K-22, K-28).

Pemakaian bahan per produk = input produksi (K-21) × pemakaian per unit masuk × (1 − porsi olah ulang produk itu) + volume produksi × pemakaian per unit jadi:
- **umpan olah** (ton), per unit masuk = bobot nilai jual relatif, hanya untuk produk gabungan (jasa olah memakai umpan pelanggan: nol; urea nol). Jadi produk bernilai jual tinggi memakai umpan lebih dari 1 ton per ton masuk;
- **gas umpan** (mmbtu), per unit masuk: urea 22 mmbtu per ton masuk unit (input produksi urea);
- olah ulang produk di luar spesifikasi (tengah 0,5%, berat 1%) **mengurangi** pemakaian per unit masuk (umpan) dengan faktor (1 − porsi olah ulang); tidak mengubah volume produksi atau unit masuk;
- **katalis dan bahan kimia penolong** (satuan bahan), per ton volume produksi: ringan 1,5; tengah 1; berat 0,5; urea 2; jasa olah 0,8.

Pemakaian per bahan = jumlah atas produk (pos rinci L2.E3.PAKAI_M). Selisih pemakaian kosong.
Input: L3.PRD80.BIAYA_LANJUT (lewat bobot mengisi L2.E3.RESEP_MASUK umpan olah), L3.PRD80.RESEP_GAS (mengisi L2.E3.RESEP_MASUK gas umpan), L3.PRD80.RESEP_KIMIA (mengisi L2.E3.RESEP_KELUAR katalis dan bahan kimia penolong), L3.PRD80.REWORK_OFFSPEC (mengisi L2.E3.REWORK_PCT). Jangan mengisi L2.E3.RESEP_MASUK, L2.E3.RESEP_KELUAR, dan L2.E3.REWORK_PCT.

**K-25 Harga bahan.** Harga per satuan (tanpa PPN, tidak diindeks) = (harga lokal + harga USD × kurs bulan itu) × (1 + skenario bahan); tanpa refraksi:
- umpan olah: harga lokal = biaya pendaratan, bea, asuransi, dan angkut 250.000 per ton; harga USD = harga acuan umpan bulan itu + premi (−8 USD);
- gas umpan: harga USD 6,5 per mmbtu, tanpa harga lokal;
- katalis dan bahan kimia: harga lokal 25.000, tanpa harga USD.

Input: L3.PRD80.ACUAN_UMPAN_USD, L3.PRD80.PREMI_UMPAN_USD, L3.PRD80.HARGA_GAS_USD (mengisi L2.E3.HARGA_USD), L3.PRD80.BIAYA_DARAT_UMPAN, L3.PRD80.HARGA_KIMIA (mengisi L2.E3.HARGA_LOKAL). Jangan mengisi L2.E3.HARGA_USD dan L2.E3.HARGA_LOKAL.

**K-26 Pembelian bahan.** Target stok akhir bahan = pemakaian bahan bulan berikut (K-03) × hari persediaan bahan ÷ hari kalender bulan itu (umpan 15 hari, bahan kimia 45 hari; gas umpan kosong: dialirkan lewat pipa tanpa stok, sehingga pembelian gas = pemakaian). Pembelian (satuan) = pemakaian + target − stok awal, minimal nol. Pembelian Rp = pembelian satuan × harga bahan bulan itu (K-25).
Input: L3.PRD80.DIO_UMPAN, L3.PRD80.DIO_KIMIA (mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian satuan); nol bila pembaginya nol. Pemakaian Rp = pemakaian × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk × bahan = pemakaian produk itu × harga rata-rata (pos rinci L2.E3.BIAYA_BAHAN).
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk, tidak lewat pool: unit **masuk** tahap × pemakaian energi per unit masuk × harga energi yang dibebankan bulan itu (lihat di bawah) × (1 + skenario energi), dijumlah atas tahap dan jenis energi:
- gas bakar proses di unit utama = 0,9 mmbtu per ton masuk × bobot unit utama (K-24);
- listrik dan uap beli di unit utama = 35 kWh per ton masuk × bobot unit utama;
- gas bakar proses di unit amonia dan urea = 5 mmbtu per ton masuk × (1 − porsi pemakaian unit utama), yaitu hanya urea;
- blending dan tangki penerima tanpa energi proses.

Harga energi yang dibebankan:
- **gas bakar proses** = harga gas USD (6,5 per mmbtu, sama dengan gas umpan) × kurs bulan itu, **tanpa** indeks inflasi, karena harganya sudah harga dolar bulan itu;
- **listrik dan uap beli** = 1.500 per kWh (tingkat harga awal) × indeks inflasi bulan itu.

Input: L3.PRD80.ENERGI_GAS_UTAMA, L3.PRD80.ENERGI_LISTRIK_UTAMA, L3.PRD80.ENERGI_GAS_PUPUK (mengisi L2.E3.ENERGI_UNIT; jangan mengisi sel itu), L2.E3.ENERGI_UNIT (sel lain kosong), L3.PRD80.HARGA_GAS_USD, L3.PRD80.HARGA_LISTRIK_BELI (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

---

## E. Upah langsung dan overhead pabrik

**K-29 Pool overhead pabrik.** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan pabrik | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | jam mesin |
| 4 | Listrik pabrik | Bagian dasar: listrik dan utilitas tetap pabrik (3 M) × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: air proses, pendingin, dan utilitas (1,5 M) × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: (pemeliharaan rutin 4 M + perawatan turnaround yang dibebankan bulan itu, Februari 9 M) × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Pemeliharaan bangunan dan tangki (0,8 M) × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Pengolahan limbah dan pemantauan emisi (1,2 M) × indeks inflasi | TETAP | jam orang |
| 9 | Mutu, laboratorium, sanitasi | Laboratorium, mutu, dan blending (1 M) × indeks inflasi | TETAP | volume produksi (ton, kelima produk termasuk jasa olah) |
| 10 | Asuransi pabrik | Asuransi pabrik dan tangki (2,2 M) × indeks inflasi | TETAP | jam mesin |

Pool 1–3 dikalikan porsi biaya bersama engine (= 1). Penyusutan pabrik memuat peralatan kilang dan pabrik pupuk, tangki timbun baru (mulai Februari), dan aset hak guna gudang pupuk sewaan (mulai Februari). Amortisasi katalis dan turnaround **bukan** bagian pool ini (K-39). Luas per produk: ringan 3, tengah 4, berat 2, urea 5, jasa olah 1.
Input: L3.PRD80.LISTRIK_TETAP, L3.PRD80.AIR_UTILITAS, L3.PRD80.PEML_RUTIN, L3.PRD80.TA_BIAYA_BEBAN, L3.PRD80.PEML_BANGUNAN, L3.PRD80.LINGKUNGAN_LIMBAH, L3.PRD80.MUTU_LAB, L3.PRD80.ASURANSI_PABRIK (mengisi L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR; jangan mengisi sel itu), L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin, pada harga awal, diisi langsung di engine: listrik 1.200.000, air 250.000, pemeliharaan mesin 900.000 per jam mesin. Bagian mengikuti kegiatan = tarif × jumlah jam mesin semua produk dan semua tahap bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap (pos rinci L2.E3.OVH_GERAK).

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu: SDM tidak langsung 10%, listrik pabrik 60%, air dan utilitas 50%, pemeliharaan mesin 50%, mutu dan sanitasi 20%. Pool lain seluruhnya tetap.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi normal 0,85). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap dibebankan langsung sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu. Selain itu, bila jumlah basis alokasi suatu pool atas semua produk nol, bagian variabel dan tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi). Di masukan ini faktor serap di bawah 1 hanya di Februari (utilisasi unit utama 0,820 karena turnaround); Januari dan Maret = 1 dan beban kapasitas menganggur nol.
Input: L3.PRD80.KAP_NORMAL_PROSES (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam mesin per produk, luas per produk, atau volume produksi per produk).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool dan tidak ada alokasi per tahap. Energi proses, upah langsung, amortisasi aset kelolaan engine, dan beban hak ambil-atau-bayar tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk; tanpa faktor serap. Ketiga unit berbasis upah BULANAN, sehingga upah harian dan borongan engine (pos memo, yang **tidak** pernah memuat biaya shift tambahan) nol di semua bulan, dan biaya shift tambahan juga nol (K-22a).
Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27, ketiga bahan) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan) − kredit produk ikutan (K-23a). Jumlah upah langsung + energi proses + overhead per produk disebut **biaya konversi diserap**; angka ini dasar akun BIAYA_DISERAP (O.2). Amortisasi aset kelolaan engine, beban hak ambil-atau-bayar, dan penambahan provisi **tidak** termasuk biaya produksi (K-37). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses ÷ hari kalender bulan itu (ringan 1, tengah 1, berat 1,5, urea 0,5; jasa olah kosong, jadi nol). Biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP).
Input: L3.PRD80.HARI_WIP_P (mengisi L2.E3.HARI_WIP; jangan mengisi L2.E3.HARI_WIP).
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per unit = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok awal + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (semua kanal) × biaya per unit. Susut penyimpanan = unit dihapus × biaya per unit, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − susut. Biaya per unit ini juga dasar klaim subsidi (K-12).
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR, L3.PRD80.LOSS_UKUR_AKT (mengisi L2.E3.SUSUT_UKUR; semuanya kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kelima produk (K-35) + beban kapasitas menganggur (K-31) + susut penyimpanan barang jadi (K-35) + beban pokok produk ikutan terjual (K-23b) + **beban aset kelolaan engine (K-39 langkah 4) + penambahan provisi pembongkaran (K-39a) + beban hak ambil-atau-bayar (K-39b langkah 5: pemakaian hak + bagian hangus)** + varians (nol) + blok yang tidak dipakai (nol). Ketiga pos tebal dibebankan langsung bulan itu, tidak lewat persediaan.

**K-38 Lingkup engine.** Paket hanya berisi engine E3: tidak ada penjualan internal, eliminasi, atau pembagian biaya bersama antar-engine (porsi biaya bersama = 1, porsi penjualan internal kosong). Kanal `c` engine dipakai bersama oleh lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN).

**K-39 Aset tetap yang dikelola engine: katalis dan turnaround.** Saldo aset ini terpisah dari register aset tetap lapis umum (K-60) dan tidak masuk pool penyusutan pabrik. Dua komponen, dihitung per bulan berurutan. Hak ambil-atau-bayar gas **bukan** bagian aset ini (K-39b).
1. **Katalis.** Amortisasi katalis = (saldo katalis awal + katalis dipasang bulan itu) × umpan gabungan diolah (K-10; tanpa umpan jasa olah) ÷ umur pakai katalis tersisa dalam umpan (diisi per bulan). Saldo akhir = awal + dipasang − amortisasi. Katalis baru dipasang Februari 45 M; katalis lama **tidak** dihapus saat penggantian.
2. **Turnaround.** Amortisasi turnaround = (saldo awal + biaya inspeksi besar dikapitalisasi bulan itu) ÷ bulan menuju turnaround berikutnya (diisi per bulan: 2 / 48 / 47). Saldo akhir = awal + dikapitalisasi − amortisasi − nilai tercatat inspeksi lama yang dihapus. Februari: dikapitalisasi 60 M dan dihapus 3 M; penghapusan dibebankan bulan itu juga. Bagian turnaround yang dibebankan (9 M) tidak masuk sini, tetapi ke pool 6 (K-29).
3. **Belanja** aset kelolaan engine bulan itu = katalis dipasang + turnaround dikapitalisasi. Dibayar tunai bulan itu (tanpa utang), disajikan di arus kas investasi (K-103), masuk dasar PPN masukan (K-81), tetapi tidak menimbulkan utang lain-lain.
4. **Beban** bulan itu = amortisasi katalis + amortisasi turnaround + inspeksi lama dihapus. Pos rinci L3.PRD80.DEPLESI_TOTAL. Seluruhnya beban pokok penjualan (K-37) dan bagian penyusutan total untuk EBITDA dan arus kas operasi (K-101, K-103).
5. Saldo aset kelolaan engine (neraca) = saldo awal + belanja (langkah 3) − beban (langkah 4) = jumlah saldo katalis dan turnaround (pos rinci L2.E3.SALDO_ASET_LAIN).

Input: L3.PRD80.KATALIS_PASANG, L3.PRD80.KAP_KATALIS, L3.PRD80.TA_BIAYA_KAP, L3.PRD80.SISA_BULAN_TA, L3.PRD80.TA_HAPUS_SISA (lewat belanja mengisi L2.E3.CAPEX_ASET_LAIN dan lewat beban mengisi L2.E3.DEPLESI_ASET_LAIN; jangan mengisi kedua sel itu).
Saldo awal: L2.E3.SALDO_ASET_LAIN (46 M), L3.PRD80.SALDO_KAT (40 M), L3.PRD80.SALDO_TA (6 M); kedua komponen berjumlah sama dengan saldo aset kelolaan engine.

**K-39a Provisi pembongkaran dan pemulihan lokasi, dan akresi.** Provisi yang dikelola engine (terpisah dari provisi umum lapis umum K-67).
- Estimasi nilai kini = estimasi biaya pembongkaran × faktor nilai kini (600 M × 0,25 = 150 M).
- Penambahan provisi bulan itu = max(0; estimasi nilai kini − saldo provisi **awal bulan**) ÷ bulan tersisa sampai pembongkaran (240). Dibebankan langsung ke beban pokok penjualan (K-37).
- Akresi bulan itu = saldo provisi **awal bulan** × tarif akresi per bulan (0,5%). Disajikan di beban keuangan (K-100), bukan beban pokok.
- Realisasi biaya pembongkaran (Maret 0,6 M) mengurangi saldo provisi; kas keluarnya masuk arus kas operasi lewat perubahan liabilitas modal kerja (K-103); tanpa PPN.
- Saldo akhir = saldo awal + penambahan + akresi − realisasi (pos rinci L2.E3.SALDO_PROVISI_LAIN). Masuk liabilitas modal kerja sebagai liabilitas operasi lain engine (K-96). Penambahan dan akresi nonkas.

Input: L3.PRD80.ESTIMASI_BONGKAR, L3.PRD80.FAKTOR_NK, L3.PRD80.SISA_BULAN_ARO (lewat penambahan mengisi L2.E3.BEBAN_PROVISI; jangan mengisi L2.E3.BEBAN_PROVISI), L3.PRD80.TARIF_AKRESI (lewat akresi mengisi L2.E3.AKRESI_LAIN; jangan mengisi L2.E3.AKRESI_LAIN), L3.PRD80.REALISASI_BONGKAR (mengisi L2.E3.REALISASI_PROVISI; jangan mengisi L2.E3.REALISASI_PROVISI).
Saldo awal: L2.E3.SALDO_PROVISI_LAIN (140 M).

**K-39b Hak ambil-atau-bayar gas (aset operasi).** Kontrak gas mewajibkan pembayaran atas volume minimum yang tidak diambil. Bagian yang masih dapat diambil kemudian dicatat sebagai uang muka (hak), yaitu aset operasi, bukan aset tetap dan bukan persediaan.
1. **Kekurangan volume.** Gas diambil = pemakaian gas umpan bulan itu (K-24; **hanya gas umpan**, gas bakar K-28 tidak ikut). Kekurangan = max(0; volume minimum harian 16.000 mmbtu × hari kalender × 90% − gas diambil). Di masukan ini kekurangan hanya terjadi di Februari.
2. **Pembayaran** ambil-atau-bayar = kekurangan × harga bahan gas umpan bulan itu (K-25). Pos rinci L3.PRD80.BAYAR_TOP. Dibayar tunai bulan itu tanpa menimbulkan utang; seluruhnya, termasuk bagian yang langsung hangus, masuk dasar PPN masukan bulan itu (K-81).
3. **Bagian hangus** = pembayaran × (1 − porsi yang masih dapat diambil kemudian, 80%).
4. **Pemakaian hak** = (saldo hak awal + pembayaran − bagian hangus) × gas susulan diambil bulan itu ÷ volume gas susulan yang masih dapat diambil (diisi per bulan; pembagi tanpa penjaga). Gas susulan diambil Januari 5.000 dan Maret 30.000 mmbtu; Februari kosong, jadi pemakaian nol.
5. **Beban** bulan itu = pemakaian hak + bagian hangus. Seluruhnya beban pokok penjualan (K-37) bulan itu, tidak lewat persediaan dan tidak masuk biaya produksi (K-34). Beban ini **bukan** penyusutan: tidak masuk penyusutan total dan tidak ditambahkan kembali di EBITDA (K-101).
6. **Saldo hak akhir** = saldo awal + pembayaran − pemakaian hak − bagian hangus. Masuk aset modal kerja sebagai aset operasi lain engine (K-95). Karena itu pembayaran dan pemakaiannya berada di arus kas **operasi** lewat perubahan aset modal kerja, bukan di investasi (K-103).

Input: L3.PRD80.MIN_GAS_HARIAN, L3.PRD80.MIN_GAS_PCT, L3.PRD80.PORSI_BISA_DIAMBIL, L3.PRD80.SISA_SUSULAN, L3.PRD80.PAKAI_SUSULAN (lewat langkah 2, 3, dan 4 mengisi L2.E3.BAYAR_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN, dan L2.E3.PAKAI_HAK_BAHAN; jangan mengisi ketiga sel itu).
Saldo awal: L2.E3.SALDO_HAK_BAHAN (2 M), L3.PRD80.SALDO_TOP (2 M); keduanya hak yang sama dan harus sama besar, jangan dijumlah.
