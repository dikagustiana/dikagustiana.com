# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-03 (makanan ringan dan roti)

Paket: lapis 1 umum, engine E2 (manufaktur pesanan, resep/BOM), lapis khusus PRD-03.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `spec-PRD-03.json`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027.

---

## A. Konvensi umum

**K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07 Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), dan harga energi proses (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, ongkos kirim per unit, listing, biaya retur per pak, NRV produk KW, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E2.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan.** Pendapatan diakui pada bulan barang dikirim ke pelanggan (kendali beralih saat penyerahan). Tidak ada pendapatan diterima di muka atau penjualan konsinyasi. Volume jual per produk × kanal = input volume × (1 + skenario volume). Pendapatan kotor = volume jual × harga daftar (setelah skenario harga).
Input: L2.E2.VOL_JUAL, L2.E2.HARGA.

**K-11 Potongan dagang (trade spend).** Potongan dagang dipotong di faktur, sebagai persen dari pendapatan kotor. Persennya sama untuk semua produk di satu kanal. Potongan mengurangi pendapatan dan dasar PPN.
Input: L3.PRD03.TRADE_SPEND (mengisi persen potongan engine; jangan mengisi L2.E2.DISKON_PCT bila baris lapis khusus diisi).

**K-12 Klaim pelanggan.** Klaim adalah persen dari pendapatan kotor. Klaim mengurangi pendapatan dan dasar PPN pada bulan penjualan.
Input: L2.E2.KLAIM_PCT.

**K-13 Retur pasar.** Retur diestimasi pada bulan penjualan sebesar persen retur × (pendapatan kotor − potongan dagang), dan mengurangi pendapatan serta dasar PPN bulan itu. Barang retur dianggap rusak dan dimusnahkan; barang itu **tidak** kembali ke persediaan, dan biaya pokoknya tetap di beban pokok (beban pokok dihitung dari volume yang dikirim). Biaya tarik dan musnah = unit retur (volume jual × persen retur) × biaya per pak retur kanal itu, dan diakui sebagai beban penjualan (lihat K-44).
Input: L3.PRD03.RETUR_PASAR (mengisi L2.E2.RETUR_PCT), L3.PRD03.BIAYA_RETUR_PAK (hasilnya mengisi L2.E2.BEBAN_JUAL_LAIN per kanal).

**K-14 Pendapatan neto.** Pendapatan neto per produk × kanal = kotor − potongan − klaim − retur. Pendapatan neto inilah dasar piutang, PPN keluaran, dan komisi.

**K-15 Produk KW (grade 2).** Unit reject total bulan itu = unit yang masuk stasiun pertama − pak bagus. Sebagian (porsi KW) dijual sebagai produk KW dengan NRV per unit. Hasilnya diakui sebagai pendapatan "Penjualan produk sampingan dan produk KW" pada bulan yang sama, dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum. Biaya produk KW tidak dipisah: seluruh biaya produksi dibebankan ke pak bagus.
Input: L2.E2.GRADE2_PCT, L2.E2.NRV_GRADE2.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan produk KW. Tidak ada kanal internal (eliminasi nol).
Input: L2.E2.PORSI_INTERNAL (kosong). Biaya pengembangan tidak dikapitalisasi: L2.E2.PORSI_KAPITAL dan L2.E2.MASA_AMORT_PENGEMBANGAN kosong.

**K-17 Blok yang tidak dipakai bisnis ini.** Liabilitas rabat atau retur terutang (bruto), aset hak pengembalian, garansi, royalti, PPnBM, cukai dan pita, PPN berbasis harga eceran: semuanya netral (input kosong).
Input: L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_*, L2.E2.ROYALTI_*, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_*, L2.E2.PPN_HT_*.

---

## C. Kapasitas dan rencana produksi

**K-20 Jam tersedia.** Jam tersedia per stasiun = hari kerja × jumlah shift × jam per shift × jumlah lini × (1 − persen henti).
Input: L2.E2.SHIFT, L2.E2.JAM_SHIFT, L2.E2.LINI, L2.E2.HENTI_PCT. Kapasitas per jam, orang per lini, dan jumlah pekerja harian hanya dipakai pembanding kapasitas (tidak memengaruhi laporan): L2.E2.KAP_JAM, L2.E2.ORANG_PER_LINI, L2.E2.HC_HARIAN.

**K-21 Alur unit antarstasiun dan reject.** Stasiun diurutkan dari hulu ke hilir. Persen reject suatu stasiun adalah persen dari unit yang **masuk** stasiun itu. Unit keluar stasiun = unit masuk × (1 − reject stasiun). Unit keluar stasiun terakhir = pak bagus (volume produksi). Karena itu, unit masuk stasiun s = volume produksi ÷ hasil kali (1 − reject) semua stasiun dari s sampai stasiun terakhir. Reject oven/goreng dan reject kemas diisi dari lapis khusus; stasiun lain tanpa reject kecuali diisi langsung.
Input: L3.PRD03.REJECT_OVEN, L3.PRD03.REJECT_KEMAS, L2.E2.REJECT_PCT (hanya stasiun selain oven dan kemas).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per stasiun = jumlah atas produk dari unit masuk stasiun × jam mesin per unit masuk. Jam orang dihitung dengan cara yang sama. Utilisasi stasiun = jam mesin ÷ jam tersedia. Utilisasi penentu = utilisasi tertinggi di antara stasiun (titik sempit). Jam mesin dan jam orang **per produk** = jumlah atas semua stasiun.
Input: L2.E2.JAM_MESIN_UNIT, L2.E2.JAM_ORANG_UNIT.

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (pak) = volume jual produk bulan berikut (K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**. Unit dihapus (kedaluwarsa di gudang) = stok barang jadi awal bulan (unit) × persen kedaluwarsa. Volume produksi (pak bagus) = volume jual + target stok akhir + unit dihapus − stok awal, minimal nol. Stok akhir unit = stok awal + produksi − jual − dihapus.
Input: L2.E2.DIO_JADI, L3.PRD03.KEDALUWARSA (mengisi L2.E2.PENGHAPUSAN_PCT).

---

## D. Bahan

**K-24 Resep adonan per pak.** Pak per batch = berat adonan per batch (kg) × (1 − susut masak) × 1.000 ÷ (berat standar per pak dalam gram × (1 + kelebihan berat)). Takaran bahan adonan per unit masuk = takaran per batch ÷ pak per batch. Hanya bahan berkelompok ADONAN yang memakai jalur ini.
Input: L3.PRD03.BERAT_ADONAN_BATCH, L3.PRD03.SUSUT_MASAK, L3.PRD03.BERAT_PAK, L3.PRD03.OVERWEIGHT, L3.PRD03.TAKARAN_BATCH, L3.PRD03.KELOMPOK_BAHAN.

**K-25 Pemakaian bahan menurut kelompok.** Pemakaian bahan dihitung di titik proses tempat bahan itu benar-benar dikonsumsi:
- **ADONAN** (tepung, gula, lemak, dan sebagainya): unit masuk stasiun pertama × takaran per unit masuk × (1 − porsi rework) × (1 + selisih pemakaian bahan). Porsi rework = trim adonan dipakai ulang + rework dari kemas dipakai ulang. Rework menggantikan bahan adonan baru saja.
- **MINYAK** (minyak goreng): unit **keluar** stasiun oven/goreng × minyak per pak × (1 + selisih pemakaian). Minyak per pak (kg) = minyak per kg hasil (termasuk minyak buang) × berat standar per pak ÷ 1.000. Rework tidak mengurangi minyak. Produk yang tidak digoreng memakai minyak nol.
- **KEMASAN** (kemasan primer, karton, label): pak bagus × pemakaian per pak bagus × (1 + selisih pemakaian). Angka pemakaian kemasan per pak sudah termasuk kemasan rusak, sehingga reject di hulu dan rework tidak mengubahnya. Kemasan primer diisi dari lapis khusus; karton dan label diisi di input resep engine dan dibaca sebagai pemakaian per pak bagus.

Pemakaian per bahan = jumlah pemakaian semua produk.
Input: L3.PRD03.TRIM_PCT, L3.PRD03.REWORK_KEMAS (keduanya mengisi L2.E2.REWORK_PCT), L3.PRD03.OIL_UPTAKE, L3.PRD03.BERAT_PAK, L3.PRD03.KEMASAN_PAK, L2.E2.RESEP (karton, label, dan bahan lain di luar jalur lapis khusus), L2.E2.SELISIH_PAKAI, L3.PRD03.KELOMPOK_BAHAN.

**K-26 Pembelian bahan.** Target stok akhir bahan (satuan) = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu. Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan. Harga bahan = (harga rupiah + harga USD × kurs) × (1 + skenario bahan). Harga ini tanpa PPN dan tidak diindeks inflasi.
Input: L2.E2.DIO_BAHAN, L2.E2.HARGA_LOKAL, L2.E2.HARGA_USD, L1.1.KURS.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan). Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Input: saldo awal stok dan nilai bahan (lihat ISIAN-MINIMUM).

**K-28 Energi proses.** Energi dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: unit **keluar** stasiun × pemakaian energi per unit keluar × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas stasiun dan jenis energi. Di PRD-03, gas dan listrik oven dihitung per kg hasil × berat standar per pak ÷ 1.000 di stasiun oven. Energi stasiun lain hanya ada bila diisi langsung.
Input: L3.PRD03.GAS_UNIT, L3.PRD03.LISTRIK_UNIT, L3.PRD03.BERAT_PAK, L2.E2.HARGA_ENERGI, L2.E2.ENERGI_UNIT (stasiun selain oven).

---

## E. Upah langsung dan overhead pabrik

**K-29 Pool overhead pabrik.** Ada sepuluh pool overhead, dengan sifat dan basis alokasi sebagai berikut:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan pabrik | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | jam mesin |
| 4 | Listrik pabrik | Dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas | Dasar × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin | Dasar × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | Mutu, laboratorium, sanitasi | Dasar × indeks inflasi | TETAP | volume produksi (pak bagus) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Porsi biaya bersama engine = 100% karena paket hanya berisi satu engine. Tidak ada kapitalisasi biaya pengembangan.
Input: L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_AIR_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK, L2.E2.PORSI_BERSAMA (= 1), L2.E2.PORSI_KAPITAL (kosong).

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool × porsi variabel pool itu. Sisanya adalah bagian tetap. Porsi variabel diisi per pool; pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E2.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi kapasitas normal). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Bila utilisasi di atas normal, overhead tetap tidak diserap lebih dari 100%.
Input: L2.E2.KAP_NORMAL.

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam mesin per produk, luas per produk, atau pak bagus per produk).

Tidak ada alokasi bertahap antarpool atau departemen jasa. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung.** Biaya SDM kelompok LANGSUNG (K-58) seluruhnya masuk biaya produk dan tidak terkena faktor serap. Pembebanannya ke produk:
- upah borongan (stasiun berbasis BORONG) ditelusuri langsung: pak keluar stasiun itu per produk × tarif borongan × indeks upah × (1 + skenario upah);
- upah harian berbasis jam (stasiun berbasis JAM) ditelusuri langsung: jam orang produk di stasiun berbasis JAM × tarif jam harian × indeks upah × (1 + skenario upah);
- gaji bulanan pekerja langsung beserta THR, bonus, dan BPJS kelompok LANGSUNG dialokasikan menurut porsi jam orang produk (semua stasiun) terhadap jumlah jam orang semua produk.

Upah staf pabrik dan pekerja tidak langsung masuk pool, bukan upah langsung.
Input: L2.E2.BASIS_UPAH, L2.E2.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN, L2.E2.JAM_ORANG_UNIT.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan + upah langsung + energi proses + overhead teralokasi. Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari WIP produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam unit. Biaya selesai (pindah ke barang jadi) = biaya produksi + WIP awal − WIP akhir.
Input: L2.E2.HARI_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per pak = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal unit + volume produksi). Beban pokok produk = volume jual (dikirim) × biaya per pak. Afkir kedaluwarsa = unit dihapus × biaya per pak, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − afkir.

**K-36 Varians produksi.** Pada bulan BP varians nol. Varians hanya timbul di bulan aktual sebagai selisih biaya produksi menurut GL terhadap kartu biaya.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok semua produk + beban kapasitas menganggur + afkir kedaluwarsa + varians (nol) + beban penurunan nilai atau usang persediaan (nol karena input kosong).
Input: L2.E2.CAD_NRV_UNIT, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT (kosong).

---

## F. Beban penjualan

**K-40 Pengiriman.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + biaya tarik dan musnah retur (K-13). Biaya retur kena PPN masukan dan masuk utang lain-lain.

---

## G. Beban umum dan administrasi

**K-45 Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-63).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-03). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.
Input: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke biaya produk (K-33);
- TIDAK_LANGSUNG ke pool 1;
- STAF_PABRIK ke pool 2;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65 Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.

**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk KW (seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + biaya tarik dan musnah retur. PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82 Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84 Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85 Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-03 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk KW tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).

**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-03; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).

**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (nol).

---

## N. Laporan

**K-100 Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102 Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103 Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.

---

## O. Lapis khusus PRD-03 yang tidak memengaruhi laporan
Umur simpan, analisis per pak (harga neto, biaya, bahan, energi, kemasan, upah, overhead, WIP, margin per pak, OEE, faktor reject), dan semua pembanding aktual (timbang, potong, reject, pak bagus, retur menurut laporan penjualan) adalah memo atau cek. Pos-pos ini tidak masuk KUNCI.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) juga hanya dipakai di bulan aktual.
Input: L3.PRD03.UMUR_SIMPAN, L3.PRD03.TIMBANG_AKTUAL, L3.PRD03.POTONG_AKTUAL, L3.PRD03.REJECT_AKTUAL, L3.PRD03.PAK_BAGUS_AKTUAL, L3.PRD03.RETUR_R2C.

---

## P. Akun TB biaya konversi dan hubungan akun laba rugi dengan laba

**K-110 Tanda dan sifat saldo TB.** Debit ditulis positif, kredit negatif. Akun laba rugi tidak punya saldo pembuka. Saldonya adalah jumlah arus sejak Januari 2027 sampai bulan itu, bukan arus satu bulan. Gaji, upah, THR, bonus, BPJS, penyusutan, overhead pabrik, dan energi proses dicatat penuh menurut sifatnya, termasuk bagian yang melekat di persediaan dan bagian yang menganggur. Beban pokok per produk, afkir kedaluwarsa, dan beban kapasitas menganggur dicatat di akunnya sendiri.

**K-111 Biaya konversi diserap (akun `BIAYA_DISERAP`).** Akun pengurang beban ini adalah lawan dari biaya pabrik yang sudah tercatat menurut sifat dan bulan itu dibebankan ke produk. Tanpa akun ini, biaya yang sama terhitung lagi saat barang terjual atau dihapus.
- Nilai satu bulan = jumlah semua produk dari tiga komponen: (1) upah langsung, yaitu seluruh biaya SDM kelompok LANGSUNG (K-33, K-58); (2) energi proses (K-28); (3) overhead teralokasi, yaitu bagian variabel dan bagian tetap yang terserap dari kesepuluh pool (K-29 sampai K-32).
- Tidak termasuk: biaya bahan (K-27), beban kapasitas menganggur (K-31), dan perubahan barang dalam proses. Jadi nilainya sama dengan biaya produksi bulan itu (K-34) dikurangi biaya bahan, sebelum penyesuaian WIP awal dan akhir.
- Nilainya mengikuti produksi bulan itu, bukan penjualan. Selisihnya terhadap biaya konversi yang ada di beban pokok dan afkir adalah perubahan biaya konversi di dalam persediaan WIP dan barang jadi.
- Saldonya kredit, ditulis negatif, dan kumulatif sejak Januari (K-110).
- Akun ini hanya ada di TB. Tidak ada pos laporan yang memakainya.

Akun `KAPITALISASI_BIAYA` (pengurang beban untuk biaya yang dikapitalisasi ke aset) bersaldo nol, karena PRD-03 tidak mengapitalisasi biaya pengembangan (K-16, K-29).

**K-112 Hubungan kontrol TB.** Berlaku di setiap akhir bulan:
- Jumlah semua akun neraca, termasuk saldo laba yang sudah memuat laba berjalan dan dikurangi dividen, sama dengan nol.
- Jumlah semua akun laba rugi, termasuk beban pajak, sama dengan minus laba bersih kumulatif sejak Januari ditambah saldo akun `IDLE`.
- `IDLE` (beban kapasitas menganggur, saldo debit kumulatif dari K-31) adalah satu-satunya akun reklasifikasi yang belum punya akun lawan di PRD-03. Overhead tetap yang menganggur tercatat di akun menurut sifat dan sekali lagi di `IDLE`. Ini hanya memengaruhi TB; di laporan laba rugi beban itu muncul satu kali (K-37).
- Saldo WIP dan barang jadi awal tahun + biaya bahan kumulatif + biaya konversi diserap kumulatif (sebagai angka positif) − beban pokok per produk kumulatif − afkir kumulatif = saldo WIP dan barang jadi akhir bulan.
