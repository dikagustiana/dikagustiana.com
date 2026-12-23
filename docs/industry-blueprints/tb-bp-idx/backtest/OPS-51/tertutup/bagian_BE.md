## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan dan pendapatan kotor kapasitas.** Usaha ini menjual dua jenis kapasitas per bulan: `kursi kelas` dan `tempat tidur asrama`. Pendapatan diakui pada bulan kursi atau tempat tidur terisi, bukan saat kas diterima.
Pendapatan kotor per jenis × golongan = unit ditagih (K-22; di paket ini sama dengan unit terisi) × tarif per unit per bulan × (1 + skenario harga).
- Tarif kursi per golongan = SPP per bulan + **uang pangkal per bulan**. Uang pangkal per bulan = uang pangkal per siswa ÷ (tahun studi × 12). Contoh masukan: reguler 1.500.000 + 12.000.000 ÷ 36; beasiswa 1.500.000 + 6.000.000 ÷ 36.
- Tarif kursi ini dikenakan pada **semua** siswa terisi, lama dan baru. Uang pangkal per bulan karena itu diakui sebagai pendapatan untuk seluruh siswa, terlepas dari berapa uang pangkal yang diterima tunai (K-18).
- Tarif tempat tidur per golongan diisi langsung.

Tarif tidak diindeks inflasi dan tidak diprorata menurut hari.
Input: L3.OPS51.TARIF_SPP, L3.OPS51.UANG_PANGKAL, L3.OPS51.TAHUN_STUDI, L3.OPS51.TARIF_ASRAMA (hasilnya mengisi L2.E5.TARIF; jangan mengisi L2.E5.TARIF).

**K-11 Potongan saudara dan beasiswa.** Potongan kursi = pendapatan kotor kursi × persen potongan golongan itu (reguler 2%, beasiswa 50%). Dasarnya tarif kursi penuh, **termasuk** bagian uang pangkal per bulan. Tempat tidur asrama tidak punya potongan (persennya kosong; keringanan beasiswa asrama sudah ada di tarifnya). Kegiatan juga tanpa potongan.
Input: L3.OPS51.POTONGAN_PCT (mengisi L2.E5.DISKON_PCT untuk kursi kelas), L2.E5.DISKON_PCT (sel tempat tidur asrama, kosong).

**K-12 Klaim pelanggan.** Tidak ada (persennya kosong). Bila diisi, klaim = (pendapatan kotor − potongan) × persen klaim.
Input: L2.E5.KLAIM_PCT (kosong).

**K-13 Beban penjualan khusus.** Biaya tes calon siswa, nominal per golongan per bulan (hanya `siswa reguler`: 6, 6, 12 juta), tidak diindeks. Disajikan di beban penjualan (K-44) dan masuk utang lain-lain (K-92), tidak masuk akrual. Tidak ada retur.
Input: L2.E5.BEBAN_JUAL_LAIN.

**K-14 Pendapatan neto kapasitas.** Per jenis × golongan = pendapatan kotor − potongan − klaim (nol).

**K-15 Kegiatan berbayar.** Tiga lini: `ekstrakurikuler` (peserta), `katering` (peserta), `buku dan seragam` (paket). Pendapatan per lini × golongan = volume kegiatan (K-23) × tarif lini itu untuk golongan itu × (1 + skenario harga). Tarif per peserta atau per paket berlaku untuk satu bulan, tidak diindeks, tanpa potongan dan klaim.
Input: L3.OPS51.TARIF_EKSTRA, L3.OPS51.TARIF_KATERING, L3.OPS51.TARIF_BUKU (ketiganya mengisi L2.E5.TARIF_LAYANAN; jangan mengisi L2.E5.TARIF_LAYANAN).

**K-16 Pendapatan neto per golongan dan pendapatan total.** Pendapatan neto golongan = pendapatan neto kursi + pendapatan neto tempat tidur (K-14) + pendapatan ketiga lini kegiatan (K-15). Pendapatan bersih di laporan = jumlah kedua golongan. Uang pangkal yang **diterima** (K-18) tidak ditambahkan ke pendapatan. Tidak ada produk sampingan dan tidak ada pelanggan internal.
Input: L2.E5.PORSI_INTERNAL (kosong).

**K-17 Blok yang tidak dipakai.** Semuanya netral (input kosong, tidak menghasilkan angka): pungutan pihak ketiga, pendapatan sewa garis lurus, insentif kontrak, properti investasi, seluruh blok konsesi, dan seluruh blok konten tayang. Dimensi perjanjian konsesi dan judul konten tidak punya anggota. Dua aturan konsesi, bernilai nol di sini karena tidak ada perjanjian konsesi: (1) utang kontraktor akhir bulan = tagihan pembangunan bulan itu, termasuk PPN yang dapat dikreditkan, × hari bayar kontraktor ÷ hari kalender, **paling banyak** sebesar saldo bulan lalu + tagihan bulan itu; (2) bunga pinjaman yang dikapitalisasi ke hak konsesi mengurangi beban keuangan dan di TB dicatat di akun tersendiri, KAPITALISASI_BUNGA (O.2).
Input (semuanya kosong): L2.E5.PUNGUT_PCT, L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.KONSESI, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-18 Uang pangkal diterima di muka.** Per golongan:
- Uang pangkal diterima bulan itu = uang pangkal per siswa × **siswa baru** (K-21a). Siswa baru di sini adalah angka **sebelum** pembatasan kursi, jadi calon yang akhirnya ditolak tetap dihitung. Tidak dikurangi potongan. Kasnya masuk bulan itu dan dicatat sebagai liabilitas "pendapatan diterima di muka".
- Penerimaan ini **tidak menambah pendapatan** (pendapatan sudah dihitung penuh di K-10).
- Tiap penerimaan dibagi rata selama tahun studi × 12 bulan (36), **mulai bulan penerimaan itu sendiri**. Bagian bulan itu = jumlah (penerimaan ÷ 36) atas semua penerimaan sejak Januari 2027 yang masanya masih berjalan. Hasilnya disebut **uang pangkal yang diperhitungkan**. Februari berarti cicilan penerimaan Januari + cicilan penerimaan Februari, dan seterusnya.
- Saldo diterima di muka = saldo bulan lalu + diterima − diperhitungkan. **Saldo pembuka tidak ikut diperhitungkan**; ia tetap terbawa utuh di saldo.
- Yang diperhitungkan bulan itu mengurangi dasar tagihan golongan itu (K-90). Ia **tidak** dikurangkan dari pendapatan.
- Saldonya masuk liabilitas modal kerja (K-96).

Input: L3.OPS51.UANG_PANGKAL, L3.OPS51.TAHUN_STUDI (hasilnya mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA; jangan mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA).
Saldo awal: L2.E5.SALDO_MUKA per golongan.

**K-19 Uang jaminan dan aset kontrak.** Tidak dipakai: penerimaan, pengembalian, dan pemotongan uang jaminan kosong, hari layanan belum bernota kosong, dan saldo pembukanya nol. Semua nol.
Input (kosong): L2.E5.DEPOSIT_TERIMA, L2.E5.DEPOSIT_KEMBALI, L2.E5.DEPOSIT_POTONG, L2.E5.HARI_BELUM_TAGIH.
Saldo awal (nol): L2.E5.SALDO_DEPOSIT, L2.E5.ASET_KONTRAK, L2.E5.SALDO_PUNGUT.

---

## C. Kapasitas, siswa, dan volume

**K-20 Kapasitas.**
- Kursi terpasang = (rombongan belajar berjalan + rombongan belajar tambahan) × kursi per rombongan. Di masukan: 24 × 30 = 720 di Januari, 25 × 30 = 750 di Februari dan Maret.
- Tempat tidur terpasang = kamar × tempat tidur per kamar (60 × 4 = 240).
- Unit tersedia = unit terpasang − unit tidak dapat dijual (kosong).
- Kapasitas bulan itu = unit tersedia × hari jual × putaran per hari, dengan hari jual = hari kalender − hari tutup jenis itu, dan putaran per hari = 1 ÷ hari jual. Hari jual saling meniadakan, sehingga **kapasitas = unit tersedia**, dalam kursi-bulan atau tempat tidur-bulan. Akibatnya hari tutup asrama 3 hari di Maret **tidak** mengurangi kapasitas, pendapatan, atau okupansi.
- Luas tersedia per jenis = unit tersedia × luas per unit (kursi 2 m², tempat tidur 7 m²).

Input: L3.OPS51.ROMBEL_AKTIF, L3.OPS51.ROMBEL_TAMBAHAN, L3.OPS51.KURSI_PER_ROMBEL, L3.OPS51.KAMAR_ASRAMA, L3.OPS51.BED_PER_KAMAR (hasilnya mengisi L2.E5.UNIT_FISIK; jangan mengisi L2.E5.UNIT_FISIK), L2.E5.UNIT_TUTUP (kosong), L2.E5.HARI_TUTUP, L2.E5.LUAS_UNIT. L2.E5.PUTARAN dihitung, jangan diisi.

**K-21 Permintaan, terisi, ditolak, okupansi.**
- Permintaan kursi per golongan = siswa diminta (K-21a) × (1 + skenario volume). Permintaan tempat tidur per golongan = penghuni asrama (diisi langsung per bulan) × (1 + skenario volume).
- Bila jumlah permintaan kedua golongan untuk suatu jenis tidak melebihi kapasitasnya, terisi = permintaan.
- Bila melebihi, dipenuhi **pro rata**: terisi per golongan = permintaan golongan × kapasitas jenis ÷ jumlah permintaan jenis. Siswa lama dan siswa baru diperlakukan sama. Tidak dibulatkan. Di masukan ini terjadi pada kursi di Januari (726,52 diminta, 720 tersedia).
- Ditolak = permintaan − terisi.
- Okupansi total = jumlah terisi kursi dan tempat tidur, semua golongan ÷ (kapasitas kursi + kapasitas tempat tidur). Kursi dan tempat tidur dijumlah lurus; siswa yang tinggal di asrama terhitung di keduanya.

Input: L3.OPS51.PENGHUNI_ASRAMA (bersama K-21a mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-21a Siswa diminta.** Per golongan, tiap bulan:
1. Siswa yang dapat melanjutkan = siswa awal × (1 − porsi lulus). Porsi lulus nol di masukan.
2. Siswa lanjut = siswa yang dapat melanjutkan × (1 − porsi mutasi keluar).
3. Siswa baru = pendaftar × porsi layak × konversi daftar ulang.
4. Siswa diminta = siswa lanjut + siswa baru.

Siswa awal **dibaca dari isian bulan itu** (640, 657, 660 dan 60, 63, 64), bukan dihitung dari siswa terisi bulan lalu. Persen keluar dan pendaftar berlaku per bulan apa adanya.
Input: L3.OPS51.SISWA_AWAL, L3.OPS51.LULUS_PCT, L3.OPS51.KELUAR_PCT, L3.OPS51.PENDAFTAR, L3.OPS51.PORSI_LAYAK, L3.OPS51.KONVERSI.

**K-22 Unit ditagih.** Yang lebih besar antara terisi dan minimum ditagih per kontrak. Minimum kosong di paket ini, jadi unit ditagih = terisi.
Input: L2.E5.MIN_TAGIH (kosong).

**K-22a Shift tambahan.** Engine ini tidak punya blok shift cadangan. Tidak ada biaya berjenjang.

**K-23 Volume kegiatan.** Volume per lini × golongan = **kursi terisi** golongan itu (K-21, sesudah pembatasan kapasitas) × angka per siswa lini itu: peserta ekstrakurikuler per siswa (0,45), peserta katering per siswa (0,65), paket buku dan seragam per siswa (0,08 di Januari, 0,02 sesudahnya). Angka per siswa sama untuk kedua golongan. Penghuni asrama **tidak** menimbulkan volume kegiatan. Volume lini = jumlah kedua golongan.
Input: L3.OPS51.PARTISIPASI_EKSTRA, L3.OPS51.PARTISIPASI_KATERING, L3.OPS51.PEMBELIAN_BUKU (ketiganya mengisi L2.E5.INTENSITAS untuk kursi kelas), L2.E5.INTENSITAS (sel tempat tidur asrama, kosong).

**K-23a Jam orang dan jam alat.**
- Jam orang per kursi per bulan = jam pelajaran per rombongan ÷ kursi per rombongan (168 ÷ 30 = 5,6). Jam orang per tempat tidur diisi langsung (3).
- Jam orang jenis = jumlah terisi jenis itu × jam orang per unit. Dihitung dari siswa **terisi**, bukan dari jumlah rombongan.
- Jam alat jenis = jumlah terisi jenis itu × jam alat per unit (kursi 6, tempat tidur 30).

Jam orang dan jam alat hanya dipakai sebagai dasar alokasi (K-32, K-33) dan dasar tarif pool (K-29a). Kebutuhan pekerja (jumlah jam orang ÷ (jam kerja per orang per hari × hari kerja)), jam orang tersedia, dan jumlah pekerja harian hanya memo; pekerja harian yang diisi 2 orang **tidak** menimbulkan biaya.
Input: L3.OPS51.JAM_PELAJARAN_ROMBEL, L3.OPS51.KURSI_PER_ROMBEL (mengisi L2.E5.JAM_ORANG_UNIT untuk kursi kelas), L2.E5.JAM_ORANG_UNIT (tempat tidur asrama), L2.E5.JAM_ALAT_UNIT, L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Hanya dari kegiatan:
- `bahan katering` = volume katering kedua golongan × bahan per peserta (22);
- `buku dan seragam` = volume paket kedua golongan × isi per paket (1).

Pemakaian bahan per kursi atau per tempat tidur kosong.
Input: L3.OPS51.BAHAN_PER_PORSI, L3.OPS51.BUKU_PER_PAKET (keduanya mengisi L2.E5.RESEP_LAYANAN), L2.E5.RESEP_LAYANAN (sel lain, kosong), L2.E5.RESEP_UNIT (kosong).

**K-26 Pembelian bahan.** Per bahan: target stok akhir = pemakaian bulan **berikut** (K-03) × hari stok bahan ÷ hari kalender **bulan itu**. Pembelian (satuan) = pemakaian + target stok akhir − stok akhir bulan lalu, minimal nol. Stok akhir = stok lalu + pembelian − pemakaian. Pembelian (Rp) = pembelian satuan × harga beli bulan itu × (1 + skenario bahan). Hari stok: bahan katering 6, buku dan seragam 60. Harga beli tidak diindeks inflasi.
Input: L2.E5.DIO_BAHAN, L3.OPS51.HARGA_BAHAN_KATERING, L3.OPS51.HARGA_BUKU (keduanya mengisi L2.E5.HARGA_LOKAL; jangan mengisi L2.E5.HARGA_LOKAL), L2.E5.HARGA_USD (kosong), L1.1.KURS (kosong).
Saldo awal: L2.E5.STOK_UNIT dan L2.E5.SALDO_BAHAN per bahan.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp bulan lalu + pembelian Rp) ÷ (stok satuan bulan lalu + pembelian satuan). Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo Rp akhir = saldo lalu + pembelian − pemakaian. Biaya bahan katering dan biaya bahan buku dan seragam memakai harga rata-rata ini, bukan harga beli. Di TB, pemakaian Rp kedua bahan didebit ke akun HPP dan mengurangi PERS_BAHAN (O.2).

**K-28 Energi langsung.** Hanya gas untuk katering = volume katering × gas per peserta (0,9) × harga gas (20.000) × indeks inflasi × (1 + skenario energi). Lini lain dan kedua jenis kapasitas tidak punya energi langsung. Biaya ini dibayar dengan faktur: masuk akrual (K-66) dan utang lain-lain (K-92), dan tidak lewat pool.
Input: L2.E5.ENERGI_UNIT_Q, L2.E5.HARGA_ENERGI, L2.E5.ENERGI_UNIT (kosong).

---

## E. Upah langsung, overhead operasi, dan beban pokok

**K-29 Pool overhead operasi.** Sepuluh pool, dengan sifat, basis alokasi, dan porsi variabel di masukan:

| No | Pool | Isi | Sifat | Porsi variabel | Basis alokasi |
|---|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | 10% | jam orang |
| 2 | Staf operasi | Biaya SDM kelompok STAF_PABRIK (K-58) | TETAP | 0 | jam orang |
| 3 | Penyusutan aset operasi | Penyusutan aset tetap (K-62) dan aset hak guna (K-64) bertujuan PABRIK | TETAP | 0 | jam alat |
| 4 | Listrik fasilitas | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | 40% | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | 40% | unit terisi |
| 6 | Pemeliharaan peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | 30% | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | 0 | luas tersedia |
| 8 | Kebersihan dan keamanan | Dasar × indeks inflasi | TETAP | 0 | luas tersedia |
| 9 | Keselamatan dan mutu | Dasar × indeks inflasi | TETAP | 0 | unit terisi |
| 10 | Asuransi operasi | Dasar × indeks inflasi (dasar kosong, jadi nol) | TETAP | 0 | jam alat |

Porsi biaya bersama engine = 1 karena paket hanya berisi satu engine; porsi ini dikalikan ke pool 1, 2, 3, dan upah langsung (K-33).
Input: L2.E5.POOL_LISTRIK_DASAR, L2.E5.POOL_AIR_DASAR, L2.E5.POOL_PEML_ALAT_DASAR, L2.E5.POOL_PEML_BANG_DASAR, L2.E5.POOL_KEBERSIHAN_DASAR, L2.E5.POOL_MUTU_DASAR, L2.E5.POOL_ASURANSI_DASAR (kosong), L2.E5.PORSI_BERSAMA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per satuan basisnya, pada harga awal:
- pool 4 (listrik): 1.400 per jam alat × jumlah jam alat kedua jenis × indeks inflasi × (1 + skenario energi);
- pool 5 (air): 7.000 per unit terisi × (kursi terisi + tempat tidur terisi, semua golongan) × indeks inflasi;
- pool 6 (pemeliharaan peralatan): 300 per jam alat × jumlah jam alat kedua jenis × indeks inflasi.

Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang masuk overhead operasi tunai (K-38), akrual, dan utang lain-lain. **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi (K-32). Bagian mengikuti kegiatan dibebankan langsung ke jenis kapasitas: pool 4 dan 6 menurut porsi jam alat, pool 5 menurut porsi unit terisi; tanpa faktor serap.
Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabelnya. Sisanya bagian tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Okupansi normal dan beban kapasitas menganggur.** Faktor serap = min(1; okupansi total (K-21) ÷ okupansi normal (0,9)). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Beban kapasitas menganggur = jumlah bagian tetap sepuluh pool × (1 − faktor serap); langsung ke beban pokok penjualan, tidak dibebankan ke jenis kapasitas. Di masukan ini faktor serap 1 di Januari dan Februari, di bawah 1 di Maret. Upah langsung tidak terkena faktor serap.
Input: L2.E5.OKUPANSI_NORMAL.

**K-32 Alokasi overhead.** Tiap pool: (bagian variabel + bagian tetap terserap) × basis jenis itu ÷ jumlah basis kedua jenis, dengan basis menurut tabel K-29 (jam orang dan jam alat dari K-23a, unit terisi dari K-21, luas tersedia dari K-20). Overhead per jenis = jumlah alokasi sepuluh pool + bagian mengikuti kegiatan jenis itu (K-29a). Tidak ada alokasi bertahap antarpool. Kegiatan (ekstrakurikuler, katering, buku) tidak menerima overhead.

**K-33 Upah langsung per jenis.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan guru dan pengasuh, honor jam lebih dan honor pelatih, THR, bonus, BPJS) × porsi jam orang jenis itu terhadap jumlah jam orang kedua jenis. Honor jam lebih guru dan honor pelatih karena itu ikut terbagi ke asrama. Kegiatan tidak menerima upah langsung; honor pelatih tidak ada di beban pokok ekstrakurikuler.
Input: L2.E5.BASIS_UPAH (kursi kelas `BORONG`, tempat tidur asrama `BULANAN`; akibatnya di K-52).

**K-34 Beban pokok per jenis dan per kegiatan.**
- Per jenis kapasitas = upah langsung (K-33) + overhead (K-32). Bahan dan energi per jenis nol.
- Per kegiatan = biaya bahan (K-27) + energi langsung (K-28). Ekstrakurikuler = nol; katering = bahan katering + gas; buku dan seragam = biaya paketnya.

Seluruh biaya operasi bulan itu menjadi beban pokok bulan itu; tidak ada barang dalam proses.

**K-36 Varians biaya operasi.** Nol pada bulan BP.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (kosong).

**K-37 Beban pokok penjualan di laporan.** Beban pokok kedua jenis kapasitas + beban pokok ketiga kegiatan + beban kapasitas menganggur (K-31).

**K-38 Padanan istilah lapis umum.** Di bagian F sampai N: "overhead operasi tunai" = pool 4 sampai 10 termasuk bagian mengikuti kegiatan pool 4–6; "energi langsung" = K-28; "pembelian bahan" = K-26; kelompok STAF_PABRIK dan tujuan PABRIK berarti staf dan aset operasi sekolah dan asrama.

---

