## B. Penjualan, pendapatan, dan royalti (engine E3)

**K-10 Pengakuan pendapatan dan harga daftar.** Pendapatan diakui pada bulan produk dimuat ke kapal pembeli (tonase final). Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Volume jual per produk × kanal (ton) = target penjualan bulanan per kontrak × (1 + skenario volume). Pendapatan kotor = volume jual × harga daftar × (1 + skenario harga).
Harga daftar per produk × kanal (Rp per ton, tanpa PPN, tidak diindeks) = harga acuan bulan itu × (kualitas jual produk ÷ kualitas harga acuan) × (1 + penyesuaian harga kanal). Kualitas dalam kal per satuan; bila kualitas acuan nol, harga daftar nol. Penyesuaian kanal yang tidak diisi bernilai nol (di masukan ini produk kualitas utama di kanal kontrak pembeli utama tanpa penyesuaian). Kualitas **rencana** tidak dipakai di harga; ia hanya untuk memo dilusi (bagian O.1). Harga daftar tercantum sebagai pos rinci L3.PRD45.HARGA_DAFTAR.
Input: L3.PRD45.TARGET_JUAL (mengisi L2.E3.VOL_JUAL; jangan mengisi L2.E3.VOL_JUAL), L3.PRD45.HARGA_ACUAN, L3.PRD45.KUALITAS_JUAL, L3.PRD45.KUALITAS_ACUAN, L3.PRD45.PREMI_KANAL (ketiganya lewat harga daftar mengisi L2.E3.HARGA; jangan mengisi L2.E3.HARGA).

**K-11 Potongan dagang.** Persen dari pendapatan kotor, per produk × kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN. Di masukan ini hanya kanal kontrak pembeli utama yang punya potongan.
Input: L2.E3.DISKON_PCT.

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor (bukan dari pendapatan sesudah potongan). Mengurangi pendapatan dan dasar PPN pada bulan penjualan. Di masukan ini hanya kanal pembeli spot yang punya klaim (klaim kualitas dan tonase).
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = persen retur × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan. Di masukan ini persen retur kosong, jadi retur nol. Barang retur tidak kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim.
Input: L2.E3.RETUR_PCT (kosong). L2.E3.BEBAN_JUAL_LAIN kosong.

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal (jumlah atas kedua produk) adalah dasar piutang, PPN keluaran, dan komisi.

**K-15 Penjualan produk ikutan.** Satu jenis produk ikutan, "low grade dan fines terjual", terbentuk di dua tahap (K-23a) dan dijual dari persediaannya (K-23b). Pendapatannya = ton produk ikutan terjual × harga jual produk ikutan × (1 + skenario harga), disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal). Harga jual produk ikutan diisi langsung di engine (Rp per ton, tetap ketiga bulan, tidak diindeks).
Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya olah dan jual. Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L2.E3.HARGA_IKUTAN, L2.E3.BIAYA_IKUTAN_PCT.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan produk ikutan. Tidak ada kanal internal (porsi penjualan internal kosong), jadi tidak ada eliminasi.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai bisnis ini.** Kontrak menurut progres, cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya, harga bahan dalam USD, refraksi bahan, hari stok bahan, tarif borongan per produk, bahan kembali ke proses (rework), selisih pemakaian bahan, hak ambil-atau-bayar bahan, dan tanda "produk tidak melalui tahap": semuanya netral karena inputnya kosong. Bila tanda "tidak melalui tahap" diisi YA untuk suatu produk dan tahap, produk itu tidak masuk tahap tersebut (ton masuk, jam, energi, dan produk ikutan tahap itu nol) dan rendemennya di tahap itu dianggap 1. Di paket ini kedua produk melewati keempat tahap. Royalti, aset tetap yang dikelola engine (properti tambang), dan provisi yang dikelola engine (reklamasi) **dipakai** di paket ini: lihat K-18, K-39, dan K-39a. Hak ambil-atau-bayar bahan (pembayaran kepada pemasok atas bahan yang belum diambil) juga kosong. Bila diisi: saldo hak = saldo bulan lalu + pembayaran − pemakaian − bagian yang hangus, dan disajikan sebagai aset operasi lain engine (K-95), bukan aset tetap; pemakaian dan bagian yang hangus masuk beban pokok (K-37), tetapi bukan penyusutan atau deplesi (K-101); pembayarannya arus kas operasi dan masuk dasar PPN masukan bulan itu (K-81) tanpa menimbulkan utang.
Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.HARGA_USD, L2.E3.REFAKSI_PCT, L2.E3.DIO_BAHAN, L2.E3.TARIF_BORONG_PRODUK, L2.E3.REWORK_PCT, L2.E3.SELISIH_PAKAI, L2.E3.TIDAK_LEWAT, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN, L2.E3.SALDO_HAK_BAHAN.

**K-18 Royalti dan utang royalti.** Beban royalti dan iuran bulan itu = tarif royalti × harga acuan bulan itu × (1 + skenario harga) × volume jual total (ton, semua produk dan kanal, sesudah skenario volume). Dasarnya harga **acuan**, tanpa koreksi kualitas, tanpa penyesuaian kanal, dan tanpa dikurangi potongan atau klaim. Royalti tidak ikut produk ikutan.
- Royalti adalah beban pokok penjualan bulan itu (K-37), bukan bahan: tidak masuk persediaan, tidak terkena skenario bahan, dan tidak dikenai PPN.
- Saldo utang royalti akhir bulan = beban royalti **bulan itu** × hari antara beban dan setoran ÷ hari kalender bulan itu (tidak ditambah saldo bulan lalu). Selisih saldo awal + beban − saldo akhir dianggap disetor tunai bulan itu; arus kasnya masuk operasi lewat perubahan liabilitas modal kerja (K-96, K-103).
- Utang royalti masuk liabilitas modal kerja sebagai liabilitas operasi lain engine (K-96), terpisah dari utang usaha dan utang lain-lain.

Input: L3.PRD45.TARIF_ROYALTI, L3.PRD45.HARGA_ACUAN (lewat beban royalti mengisi L2.E3.BEBAN_ROYALTI; jangan mengisi L2.E3.BEBAN_ROYALTI), L3.PRD45.HARI_BAYAR_ROYALTI (mengisi L2.E3.HARI_BAYAR_ROYALTI; jangan mengisi L2.E3.HARI_BAYAR_ROYALTI).
Saldo awal: L2.E3.SALDO_UTANG_ROYALTI.

---

## C. Kapasitas, rendemen, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × jumlah shift × jam per shift × jumlah lini × (1 − persen henti tahap itu). Persen henti per tahap diisi di lapis khusus; henti penggalian dan henti crushing berubah per bulan (Februari musim hujan).
Input: L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L3.PRD45.HENTI_GALI, L3.PRD45.HENTI_CRUSH, L3.PRD45.HENTI_HAUL, L3.PRD45.HENTI_LOAD (masing-masing mengisi L2.E3.HENTI_PCT tahapnya; jangan mengisi L2.E3.HENTI_PCT).
Input yang hanya dipakai pembanding kapasitas dan cek jumlah orang (tidak memengaruhi laporan): kapasitas input per jam per lini (ton per jam, diisi di engine untuk keempat tahap), orang per lini, dan jumlah pekerja harian: L2.E3.KAP_JAM, L2.E3.ORANG_PER_LINI, L2.E3.HC_HARIAN.

**K-21 Alur massa antartahap dan rendemen.** Empat tahap berurutan dari hulu ke hilir: penggalian dan grade control, crushing screening dan blending, hauling dan stockpile pelabuhan, pemuatan dan tonase final. Rendemen suatu tahap = ton keluar bagus ÷ ton masuk tahap itu. Ton keluar tahap = ton masuk × rendemen tahap. Ton keluar tahap terakhir = volume produksi (ton dimuat, K-23). Karena itu ton masuk tahap s = volume produksi ÷ hasil kali rendemen semua tahap dari s sampai tahap terakhir (termasuk s). Ton masuk tahap pertama disebut **input produksi** (ton cadangan yang digali). Ton keluar tahap penggalian disebut **ton ROM** (run of mine); ton ROM semua produk dipakai deplesi dan reklamasi (K-39, K-39a).
Rendemen per produk per tahap, semuanya per ton masuk tahap itu dan diisi langsung:
- penggalian dan grade control: rendemen cadangan menjadi ROM;
- crushing screening dan blending: rendemen pengolahan;
- hauling dan stockpile pelabuhan: rendemen angkut (ton tiba ÷ ton berangkat);
- pemuatan dan tonase final: rendemen pemuatan.

Rendemen **tidak** dikurangi porsi produk ikutan: porsi produk ikutan (K-23a) adalah angka terpisah, dan selisih 1 − rendemen − porsi produk ikutan tahap itu adalah susut tak terpakai (hanya memo). Rendemen yang tidak diisi dianggap 1.
Input: L3.PRD45.REND_GALI, L3.PRD45.REND_CRUSH, L3.PRD45.REND_HAUL, L3.PRD45.REND_LOAD (masing-masing mengisi L2.E3.REND_PCT tahapnya; jangan mengisi L2.E3.REND_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari ton **masuk** tahap × jam mesin per ton masuk. Tahap penggalian **tidak** punya jam mesin (alat milik kontraktor), jadi jam mesinnya nol dan utilisasinya nol; henti penggalian hanya mengubah jam tersedia tahap itu. Jam orang dihitung dengan cara yang sama memakai jam orang per ton masuk (diisi untuk keempat tahap). Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); nilainya boleh di atas 1; tahap dengan jam tersedia nol berutilisasi nol. Utilisasi penentu = utilisasi tertinggi di antara keempat tahap (di masukan ini tahap crushing screening dan blending di ketiga bulan; Februari dan Maret di atas 1). Jam mesin dan jam orang **per produk** = jumlah atas keempat tahap.
Input: L3.PRD45.JAM_CRUSH, L3.PRD45.JAM_HAUL, L3.PRD45.JAM_LOAD (masing-masing mengisi L2.E3.JAM_MESIN_UNIT tahapnya; jangan mengisi L2.E3.JAM_MESIN_UNIT), L3.PRD45.JAM_ORANG_TAHAP (semua tahap; mengisi L2.E3.JAM_ORANG_UNIT; jangan mengisi L2.E3.JAM_ORANG_UNIT).

**K-22a Shift tambahan.** Tiap tahap boleh punya shift cadangan (di paket ini hanya tahap crushing screening dan blending: satu shift). Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti), yaitu jam satu shift. Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar). Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong, tidak ada shift yang dibuka. Jam tersedia termasuk shift tambahan = jam tersedia shift dasar + shift dibuka × jam mesin per shift (hanya untuk cek kapasitas).
Biaya shift tambahan tahap = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini bukan per ton: ia melompat saat shift dibuka. Biaya ini **tidak** termasuk upah harian dan borongan engine (K-33); ia baru ditambahkan pada upah harian dan borongan kelompok LANGSUNG di lapis umum (K-52), ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan ikut dialokasikan ke produk bersama seluruh biaya SDM langsung (K-33). Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31).
Pada masukan ini jam mesin crushing di Januari di bawah jam tersedia shift dasar (tidak ada shift dibuka); di Februari (henti hujan dan penumpukan stok) dan Maret jam mesin crushing melebihi jam tersedia shift dasar, sehingga **satu** shift tambahan dibuka di tahap itu pada kedua bulan tersebut.
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi (stok pelabuhan).** Target stok akhir barang jadi (ton) = volume jual produk bulan berikut (semua kanal, K-03) × hari stok produk di pelabuhan ÷ hari kalender **bulan itu**. Ton dihapus (susut opname dari survei stockpile) = stok barang jadi awal bulan × persen susut opname. Volume produksi = volume jual + target stok akhir + ton dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus.
Input: L3.PRD45.HARI_STOK_JADI (mengisi L2.E3.DIO_JADI), L3.PRD45.SUSUT_OPNAME (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk = ton masuk tahap asalnya × porsi produk ikutan per ton masuk tahap itu, dengan dua tahap asal untuk satu jenis yang sama:
- low grade: tahap penggalian dan grade control (porsi low grade dari penggalian);
- fines dan oversize: tahap crushing screening dan blending (porsi fines dan oversize).

Jumlah ton terbentuk = jumlah atas kedua produk dan kedua tahap.
Nilai realisasi neto (NRV) per ton produk ikutan = harga jual produk ikutan × (1 + skenario harga) × (1 − persen biaya olah dan jual).
Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan produk ikutan = ton terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi produk utama asalnya (kredit produk ikutan per produk = ton terbentuk asal produk itu, kedua tahap, × NRV).
Input: L3.PRD45.KOEF_LOWGRADE, L3.PRD45.KOEF_FINES (masing-masing mengisi L2.E3.KOEF_IKUTAN tahapnya; jangan mengisi L2.E3.KOEF_IKUTAN), L2.E3.HARGA_IKUTAN, L2.E3.BIAYA_IKUTAN_PCT.

**K-23b Persediaan dan penjualan produk ikutan.** Target stok akhir (ton) = ton terbentuk bulan berikut (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu. Ton terjual = max(0; stok awal + ton terbentuk − target stok akhir). Stok akhir = stok awal + terbentuk − terjual.
Metode rata-rata tertimbang bulanan: nilai rata-rata per ton = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + ton terbentuk); nol bila pembaginya nol. Beban pokok produk ikutan = ton terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan. Beban pokok produk ikutan masuk beban pokok penjualan (K-37). Pendapatannya di K-15 memakai harga jual penuh, bukan NRV.
Input: L2.E3.DIO_IKUTAN.
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

---

## D. Jasa kontraktor dan energi

**K-24 Pemakaian jasa kontraktor.** Dua "bahan" engine adalah jasa kontraktor yang dihitung per ton. Jalur pemakaian per produk:
- jasa penambangan dan pengupasan: input produksi (ton masuk tahap penggalian, K-21) × jasa per ton masuk penggalian (di masukan ini 1 untuk kedua produk);
- jasa angkutan: volume produksi (ton keluar tahap pemuatan, K-23) × jasa angkut per ton (di masukan ini 1). Basisnya volume **produksi**, bukan ton terjual dan bukan ton keluar tahap hauling.

Pemakaian per jasa = jumlah atas produk. Satuan: ton. Rework dan selisih pemakaian kosong (K-17), jadi tidak mengubah pemakaian.
Input: L3.PRD45.RESEP_JASA (mengisi L2.E3.RESEP_MASUK untuk jasa penambangan; jangan mengisi L2.E3.RESEP_MASUK), L3.PRD45.ANGKUT_TON (mengisi L2.E3.RESEP_KELUAR untuk jasa angkutan; jangan mengisi L2.E3.RESEP_KELUAR).

**K-25 Harga jasa kontraktor.** Harga per ton (tanpa PPN, tidak diindeks):
- jasa penambangan dan pengupasan, per ton masuk penggalian = biaya pengupasan per ton + tarif gali dan muat per ton. Biaya pengupasan per ton = rasio pengupasan (bcm per ton) × tarif kontraktor per bcm × (1 + eskalasi BBM). Rasio kupas dan eskalasi berubah per bulan;
- jasa angkutan = tarif angkut per ton.

Keduanya × (1 + skenario bahan). Tidak ada refraksi dan tidak ada harga USD. Harga ini adalah harga pembelian jasa bulan itu (pos rinci L2.E3.HARGA_BAHAN).
Input: L3.PRD45.STRIP_RATIO, L3.PRD45.TARIF_OB, L3.PRD45.ESKALASI_BBM, L3.PRD45.TARIF_GALI (lewat harga jasa penambangan), L3.PRD45.TARIF_ANGKUT (semuanya mengisi L2.E3.HARGA_LOKAL jasa masing-masing; jangan mengisi L2.E3.HARGA_LOKAL).

**K-26 Pembelian jasa (tanpa persediaan).** Jasa tidak disimpan: hari stok bahan kosong, jadi target stok akhir nol, dan stok serta saldo awal nol. Pembelian (ton) = pemakaian + target stok akhir (nol) − stok awal (nol) = pemakaian, minimal nol. Pembelian (Rp) = pembelian ton × harga jasa bulan itu (K-25). Pembelian jasa diperlakukan sebagai pembelian bahan di lapis umum: masuk dasar PPN masukan (K-81) dan utang usaha bahan (K-91).
Saldo awal (nol): L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian); nol bila pembaginya nol. Karena stok selalu nol, harga rata-rata = harga jasa bulan itu dan saldo akhir Rp = nol. Biaya jasa per produk = pemakaian produk itu × harga rata-rata.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: ton **masuk** tahap × pemakaian energi per ton masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi. Di paket ini energi proses hanya di tahap crushing screening dan blending, untuk kedua produk: solar dan genset (liter per ton) dan listrik (kWh per ton). Harga solar berubah per bulan (Maret naik); tarif listrik tetap. Harga energi diisi pada tingkat harga Desember 2026 dan diindeks inflasi seperti pos lain (K-07).
Input: L3.PRD45.SOLAR_CRUSH, L3.PRD45.LISTRIK_CRUSH (mengisi L2.E3.ENERGI_UNIT tahap crushing; jangan mengisi L2.E3.ENERGI_UNIT), L3.PRD45.HARGA_SOLAR, L3.PRD45.HARGA_LISTRIK (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

---

## E. Upah langsung, overhead pabrik, aset tambang, dan provisi reklamasi

**K-29 Pool overhead pabrik.** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan pabrik | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | jam mesin |
| 4 | Listrik pabrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | Mutu, laboratorium, sanitasi | Dasar × indeks inflasi | TETAP | volume produksi (ton dimuat) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Pool 1–3 dikalikan porsi biaya bersama engine; porsi itu 1 karena paket hanya berisi satu engine. Jam orang, jam mesin, dan volume produksi per produk menurut K-22 dan K-23. Penyusutan pabrik memuat crusher dan conveyor, genset baru (mulai Februari), dan aset hak guna lahan stockpile pelabuhan (mulai Februari). Deplesi properti tambang **bukan** bagian pool ini (K-39).
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin, pada harga awal; ketiganya diisi di paket ini. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk dan semua tahap bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap. Ia menambah overhead per produk (K-34).

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di paket ini porsi variabel diisi untuk SDM tidak langsung, listrik pabrik, air dan utilitas, pemeliharaan mesin, dan mutu dan sanitasi.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi kapasitas normal). Utilisasi penentu memakai jam tersedia **shift dasar** (K-22), walaupun shift tambahan dibuka. Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Selain itu, bila jumlah basis alokasi suatu pool atas semua produk bernilai nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (di masukan ini tidak terjadi). Di masukan ini faktor serap di bawah 1 hanya di Januari (utilisasi crushing di bawah kapasitas normal); Februari dan Maret faktor serap = 1 dan beban kapasitas menganggur nol.
Input: L3.PRD45.KAP_NORMAL_L3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam mesin per produk, luas per produk, atau ton dimuat per produk).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses, jasa kontraktor, upah langsung, royalti, deplesi, dan reklamasi tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan termasuk biaya shift tambahan, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Tidak ada penelusuran langsung per tahap, dan tidak terkena faktor serap.
Upah harian dan borongan **engine** (pos rinci L2.E3.UPAH_VARIABEL) = (jam orang di tahap berbasis JAM × tarif jam harian + ton **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah). Pos ini **tidak** memuat biaya shift tambahan; biaya shift baru ditambahkan di lapis umum (K-52). Basis upah tiap tahap: penggalian dan grade control BULANAN, crushing screening dan blending BULANAN, hauling dan stockpile pelabuhan JAM, pemuatan dan tonase final BORONG (ton keluar pemuatan = volume produksi).
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN, L3.PRD45.JAM_ORANG_TAHAP.

**K-34 Biaya produksi dan barang dalam proses (stok ROM dan produk di area olah).** Biaya produksi produk bulan itu = biaya jasa kontraktor (K-27, kedua jasa) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan) − kredit produk ikutan (K-23a). Royalti, deplesi, dan penambahan provisi reklamasi **tidak** termasuk biaya produksi (K-37). Jumlah upah langsung + energi proses + overhead per produk disebut **biaya konversi**; di TB jumlah itu juga dicatat di akun `BIAYA_DISERAP` (O.2). Pencatatan ini tidak mengubah biaya produksi. Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari stok ROM dan produk di area olah ÷ hari kalender bulan itu. WIP tidak dilacak dalam ton. Biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP).
Input: L3.PRD45.HARI_ROM (mengisi L2.E3.HARI_WIP; jangan mengisi L2.E3.HARI_WIP).
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per ton = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dimuat, semua kanal) × biaya per ton. Susut opname = ton dihapus × biaya per ton, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − susut opname.
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kedua produk + beban kapasitas menganggur + susut opname barang jadi + beban pokok produk ikutan terjual (K-23b) + **royalti (K-18) + deplesi properti tambang (K-39) + penambahan provisi reklamasi (K-39a)** + varians (nol) + pos blok yang tidak dipakai (nol, K-17). Ketiga pos tebal itu dibebankan langsung bulan itu, tidak lewat persediaan.

**K-38 Lingkup engine.** Paket hanya berisi engine E3, jadi tidak ada penjualan internal, eliminasi, atau pembagian biaya bersama antar-engine: porsi biaya bersama = 1 dan porsi penjualan internal kosong. Kanal `c` engine dipakai bersama oleh lapis umum (piutang, porsi kena PPN, cadangan kerugian, komisi, pengiriman, listing).

**K-39 Properti tambang dan deplesi.** Properti dan pengembangan tambang adalah aset tetap yang dikelola engine (terpisah dari register aset tetap lapis umum K-60, dan tidak masuk pool penyusutan pabrik).
- Pengeluaran properti dan pengembangan tambang bulan itu menambah saldo, dibayar tunai pada bulan itu (tanpa utang), disajikan di arus kas investasi (K-103), dan dikenai PPN masukan (K-81) tanpa menimbulkan utang lain-lain.
- Tarif deplesi per ton = (saldo properti tambang **awal bulan** + pengeluaran bulan itu) ÷ cadangan tersisa bulan itu (ton, diisi per bulan). Metode unit produksi.
- Deplesi bulan itu = tarif deplesi × ton ROM semua produk (ton keluar tahap penggalian, K-21).
- Saldo akhir = saldo awal + pengeluaran − deplesi.
- Deplesi dibebankan langsung ke beban pokok penjualan bulan itu (K-37), bukan ke persediaan. Deplesi termasuk penyusutan total untuk EBITDA dan arus kas operasi (K-101, K-103), tetapi tidak termasuk beban penyusutan aset tetap lapis umum.

Tarif deplesi tercantum sebagai pos rinci L3.PRD45.TARIF_DEPLESI dan saldo akhir sebagai L2.E3.SALDO_ASET_LAIN.
Input: L3.PRD45.CAPEX_TAMBANG (mengisi L2.E3.CAPEX_ASET_LAIN; jangan mengisi L2.E3.CAPEX_ASET_LAIN), L3.PRD45.CADANGAN_TON (lewat deplesi mengisi L2.E3.DEPLESI_ASET_LAIN; jangan mengisi L2.E3.DEPLESI_ASET_LAIN).
Saldo awal: L2.E3.SALDO_ASET_LAIN.

**K-39a Provisi reklamasi dan akresi.** Provisi reklamasi dan penutupan tambang adalah provisi yang dikelola engine (terpisah dari provisi umum lapis umum K-67).
- Beban reklamasi per ton = max(0; estimasi biaya reklamasi dan penutupan − saldo provisi **awal bulan**) ÷ cadangan tersisa bulan itu (ton). Pos rinci L3.PRD45.TUTUP_TON.
- Penambahan provisi bulan itu = beban reklamasi per ton × ton ROM semua produk (sama dengan K-39). Dibebankan langsung ke beban pokok penjualan (K-37).
- Akresi bulan itu = saldo provisi **awal bulan** × tarif akresi bulanan. Akresi disajikan di beban keuangan (K-100), bukan beban pokok.
- Pencairan provisi untuk kegiatan reklamasi (diisi per bulan) mengurangi saldo provisi. Kas keluarnya masuk arus kas operasi lewat perubahan liabilitas modal kerja (K-103); tidak ada PPN.
- Saldo akhir = saldo awal + penambahan + akresi − pencairan. Saldo ini masuk liabilitas modal kerja sebagai liabilitas operasi lain engine (K-96). Penambahan dan akresi bersifat nonkas.

Luas lahan terganggu diisi tetapi hanya dipakai pembanding aktual (memo, bagian O.1); ia tidak menggerakkan angka laporan. Saldo akhir tercantum sebagai pos rinci L2.E3.SALDO_PROVISI_LAIN.
Input: L3.PRD45.ESTIMASI_TUTUP (lewat penambahan provisi mengisi L2.E3.BEBAN_PROVISI; jangan mengisi L2.E3.BEBAN_PROVISI), L3.PRD45.TARIF_AKRESI (lewat akresi mengisi L2.E3.AKRESI_LAIN; jangan mengisi L2.E3.AKRESI_LAIN), L3.PRD45.REALISASI_RECL (mengisi L2.E3.REALISASI_PROVISI; jangan mengisi L2.E3.REALISASI_PROVISI), L3.PRD45.LUAS_LAHAN (memo).
Saldo awal: L2.E3.SALDO_PROVISI_LAIN.
