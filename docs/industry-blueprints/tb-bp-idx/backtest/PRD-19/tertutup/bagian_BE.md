## B. Penjualan dan pendapatan (engine E3)

**K-10 Pengakuan pendapatan.** Pendapatan diakui pada bulan kertas kemasan atau karton gelombang dikirim ke pelanggan. Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Volume jual per produk × kanal (ton) = input volume × (1 + skenario volume). Pendapatan kotor = volume jual × harga daftar × (1 + skenario harga). Pasangan produk × kanal yang volumenya kosong tidak menghasilkan pendapatan (di masukan ini karton gelombang hanya dijual ke kanal pabrik pengguna kemasan).
Harga daftar per produk × kanal (Rp per ton, tanpa PPN, tidak diindeks) dihitung di lapis khusus dari harga dasar dan bauran mutu: harga daftar = harga dasar produk × kanal × (1 − (1 − porsi output grade utama produk itu) × potongan harga grade kedua produk itu). Artinya bagian output yang bukan grade utama dijual dengan potongan harga grade kedua, dan harga daftar adalah rata-rata tertimbangnya. Sel produk × kanal tanpa harga dasar berharga daftar nol. Harga daftar tercantum sebagai pos rinci L3.PRD19.HARGA_DAFTAR.
Input: L2.E3.VOL_JUAL, L3.PRD19.HARGA_DASAR, L3.PRD19.PORSI_GRADE_A, L3.PRD19.DISKON_GRADE_B (ketiganya lewat harga daftar mengisi L2.E3.HARGA; jangan mengisi L2.E3.HARGA).

**K-11 Potongan dagang.** Persen dari pendapatan kotor, per produk × kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN. Di masukan ini diisi untuk ketiga pasangan produk × kanal yang punya volume.
Input: L2.E3.DISKON_PCT.

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor (bukan dari pendapatan sesudah potongan). Mengurangi pendapatan dan dasar PPN pada bulan penjualan. Di masukan ini hanya kanal pabrik pengguna kemasan yang punya klaim (kedua produk).
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = persen retur × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN. Barang retur dianggap rusak dan **tidak** kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya penanganan retur di paket ini. Di masukan ini hanya kanal pabrik pengguna kemasan yang punya retur (kedua produk).
Input: L2.E3.RETUR_PCT. L2.E3.BEBAN_JUAL_LAIN kosong.

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal (jumlah atas kedua produk) adalah dasar piutang, PPN keluaran, dan komisi.

**K-15 Penjualan produk ikutan (afal).** Satu jenis produk ikutan, **afal kertas dan trim**, terbentuk di rewinding dan potong (kertas kemasan) dan di converting karton gelombang (karton) (K-23a) dan dijual dari persediaannya (K-23b). Pendapatannya = ton afal terjual × harga jual afal bulan itu × (1 + skenario harga), disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal). Harga afal naik di Maret.
Beban olah dan jual afal = pendapatan afal × persen biaya olah dan jual. Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L3.PRD19.HARGA_IKUTAN_L3 (per bulan; mengisi L2.E3.HARGA_IKUTAN, jangan mengisi L2.E3.HARGA_IKUTAN), L3.PRD19.BIAYA_OLAH_IKUTAN (mengisi L2.E3.BIAYA_IKUTAN_PCT, jangan mengisi L2.E3.BIAYA_IKUTAN_PCT).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan afal. Tidak ada kanal internal (porsi penjualan internal kosong), jadi tidak ada eliminasi. Kertas roll yang dipakai converting **tidak** diambil dari produksi kertas kemasan sendiri; ia dibeli sebagai bahan (K-24, K-25), sehingga tidak ada penjualan antarproduk.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai bisnis ini dan rute produk.** Kontrak menurut progres, royalti dan iuran, cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya, aset tetap dan provisi yang dikelola engine, harga bahan dalam USD, tarif borongan (tahap dan per produk), dan selisih pemakaian bahan: semuanya netral karena inputnya kosong. Blok hak ambil-atau-bayar bahan (uang muka hak, pemakaian, dan hak yang hangus) juga kosong.
**Rute produk dipakai.** Tanda "produk tidak melalui tahap" diisi YA (sama setiap bulan) untuk empat pasangan: karton gelombang di pulping dan pembersihan stock, di mesin kertas, dan di rewinding dan potong; kertas kemasan di converting karton gelombang. Untuk pasangan bertanda YA: ton masuk tahap itu nol, sehingga jam mesin, jam orang, energi, dan afal tahap itu juga nol, dan rendemen tahap itu dianggap 1 dalam perkalian rendemen hilir (K-21). Jadi kertas kemasan hanya melalui tiga tahap pertama dan karton gelombang hanya melalui converting.
Bahan kembali ke proses (broke) **dipakai** untuk kertas kemasan; lihat K-24.
Input: L2.E3.TIDAK_LEWAT, L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN, L2.E3.HARGA_USD, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L2.E3.SELISIH_PAKAI.
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN, L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

---

## C. Kapasitas, rendemen, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × jumlah shift × jam per shift × jumlah lini × (1 − persen henti tahap itu). Persen henti tiap tahap diisi di lapis khusus satu angka per tahap.
Input: L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L3.PRD19.HENTI_PULP, L3.PRD19.HENTI_MESIN, L3.PRD19.HENTI_REWIND, L3.PRD19.HENTI_CONV (masing-masing mengisi L2.E3.HENTI_PCT tahapnya; jangan mengisi L2.E3.HENTI_PCT).
Input yang hanya dipakai pembanding kapasitas dan cek jumlah orang (tidak memengaruhi laporan): kapasitas input per jam per lini (ton per jam, diisi di engine untuk keempat tahap), orang per lini, dan jumlah pekerja harian: L2.E3.KAP_JAM, L2.E3.ORANG_PER_LINI, L2.E3.HC_HARIAN.

**K-21 Alur massa antartahap dan rendemen.** Empat tahap berurutan dari hulu ke hilir: pulping dan pembersihan stock, mesin kertas, rewinding dan potong, converting karton gelombang. Rendemen suatu tahap = ton keluar bagus ÷ ton masuk tahap itu.
- Ton keluar tahap = ton masuk × rendemen tahap. Ton keluar tahap terakhir yang dilalui = volume produksi (ton barang jadi, K-23).
- **Rendemen hilir.** Untuk tiap tahap s, hitung hasil kali rendemen semua tahap dari s sampai tahap terakhir daftar (termasuk s), dengan rendemen tahap yang tidak dilalui produk itu = 1 (K-17). Ton masuk rantai di tahap s = volume produksi ÷ hasil kali itu.
- Ton masuk tahap s = ton masuk rantai di tahap s bila produk melalui tahap s; **nol** bila tidak.
- **Input produksi** (ton masuk tahap pertama) = ton masuk rantai di tahap **pertama daftar** (pulping), walaupun produk tidak melalui tahap itu. Untuk karton gelombang nilainya sama dengan ton masuk converting (semua rendemen di hulunya dianggap 1). Input produksi menjadi dasar resep per ton masuk (K-24).

Rendemen per produk per tahap (per ton masuk tahap itu):
- pulping dan pembersihan stock: rendemen stock = (1 − kadar air OCC) × (1 − kadar sampah OCC), dihitung di lapis khusus. Untuk kertas kemasan 0,9 × 0,92 = 0,828. Untuk karton kadar air dan sampah kosong, jadi rendemen stock karton = 1 (tidak berpengaruh karena karton tidak melalui pulping). Tercantum sebagai pos rinci L3.PRD19.REND_STOCK;
- mesin kertas: rendemen mesin, diisi langsung (hanya kertas kemasan);
- rewinding dan potong: rendemen rewinding, diisi langsung (hanya kertas kemasan);
- converting karton gelombang: rendemen converting, diisi langsung (hanya karton gelombang).

Rendemen **tidak** dikurangi porsi afal: porsi afal (K-23a) adalah angka terpisah, dan selisih 1 − rendemen − porsi afal tahap itu adalah susut tak terpakai (hanya memo). Rendemen yang tidak diisi untuk tahap yang dilalui dianggap 1. Broke (K-24) **tidak** mengubah rendemen dan ton masuk tahap.
Input: L3.PRD19.KADAR_AIR, L3.PRD19.SAMPAH_PCT (lewat rendemen stock mengisi L2.E3.REND_PCT tahap pulping), L3.PRD19.REND_MESIN, L3.PRD19.REND_REWIND, L3.PRD19.REND_CONV (masing-masing mengisi L2.E3.REND_PCT tahapnya). Jangan mengisi L2.E3.REND_PCT.

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari ton **masuk** tahap × jam mesin per ton masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per ton masuk. Jam mesin dan jam orang **per produk** = jumlah atas keempat tahap.
Jam mesin per ton masuk:
- pulping: diisi langsung (kertas kemasan);
- mesin kertas: 1 ÷ kapasitas mesin kertas per jam, dengan kapasitas per jam (ton per jam) = kecepatan × lebar × gramatur × faktor konversi, per produk. Bila kapasitas per jam nol (karton: parameternya kosong), jam mesin per ton = nol. Untuk kertas kemasan kapasitasnya 180 × 1,8 × 125 × 0,00006 = 2,43 ton per jam. Tercantum sebagai pos rinci L3.PRD19.JAM_MESIN_KERTAS;
- rewinding dan potong: diisi langsung (kertas kemasan);
- converting karton gelombang: diisi langsung (karton gelombang).

Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); nilainya boleh di atas 1; tahap dengan jam tersedia nol berutilisasi nol. Utilisasi penentu = utilisasi tertinggi di antara keempat tahap. Di masukan ini tahap penentu adalah converting di Januari (±0,74) dan Maret (±1,07, di atas 1), dan mesin kertas di Februari (±0,95).
Input: L3.PRD19.JAM_PULP, L3.PRD19.KECEPATAN, L3.PRD19.LEBAR, L3.PRD19.GSM, L3.PRD19.FAKTOR_KAP, L3.PRD19.JAM_REWIND, L3.PRD19.JAM_CONV (semuanya mengisi L2.E3.JAM_MESIN_UNIT tahapnya; jangan mengisi L2.E3.JAM_MESIN_UNIT), L3.PRD19.JAM_ORANG_TAHAP (semua tahap; mengisi L2.E3.JAM_ORANG_UNIT; jangan mengisi L2.E3.JAM_ORANG_UNIT).

**K-22a Shift tambahan.** Tiap tahap boleh punya shift cadangan (di paket ini hanya converting karton gelombang: satu shift). Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti), yaitu jam satu shift. Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar). Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong, tidak ada shift yang dibuka. Jam tersedia termasuk shift tambahan = jam tersedia shift dasar + shift dibuka × jam mesin per shift (hanya untuk cek kapasitas).
Biaya shift tambahan tahap = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini bukan per ton: ia melompat saat shift dibuka. Biaya ini **tidak** termasuk upah harian engine (K-33); ia baru ditambahkan pada upah harian dan borongan kelompok LANGSUNG di lapis umum (K-52), ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan ikut dialokasikan ke produk bersama seluruh biaya SDM langsung menurut jam orang kedua produk (K-33). Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31).
Pada masukan ini jam mesin converting di Januari dan Februari di bawah jam tersedia shift dasar (tidak ada shift dibuka); di Maret jam mesin converting melebihi jam tersedia shift dasar, sehingga **satu** shift tambahan dibuka dan biayanya timbul di Maret saja.
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (ton) = volume jual produk bulan berikut (semua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**. Ton dihapus (susut opname) = stok barang jadi awal bulan × persen susut opname. Volume produksi = volume jual + target stok akhir + ton dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus. (Stok kertas kemasan pembuka besar, sehingga produksi Januari rendah.)
Input: L3.PRD19.HARI_STOK_JADI (mengisi L2.E3.DIO_JADI), L3.PRD19.SUSUT_OPNAME (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Afal terbentuk dan kreditnya.** Afal terbentuk = ton masuk tahap asalnya × porsi trim per ton masuk tahap itu:
- trim rewinding: tahap rewinding dan potong (hanya kertas kemasan);
- trim corrugator: tahap converting karton gelombang (hanya karton gelombang).

Porsi yang tidak diisi untuk suatu produk bernilai nol. Jumlah afal = jumlah atas produk dan tahap.
Nilai realisasi neto (NRV) per ton afal = harga jual afal bulan itu × (1 + skenario harga) × (1 − persen biaya olah dan jual).
Afal dinilai pada NRV saat terbentuk: nilai masuk persediaan afal = ton terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi produk utama asalnya (kredit afal per produk = ton afal asal produk itu × NRV).
Input: L3.PRD19.TRIM_REWIND, L3.PRD19.TRIM_CONV (masing-masing mengisi L2.E3.KOEF_IKUTAN tahapnya; jangan mengisi L2.E3.KOEF_IKUTAN), L3.PRD19.HARGA_IKUTAN_L3, L3.PRD19.BIAYA_OLAH_IKUTAN.

**K-23b Persediaan dan penjualan afal.** Target stok akhir afal (ton) = ton afal terbentuk bulan berikut (K-03) × hari stok afal ÷ hari kalender bulan itu. Ton terjual = max(0; stok awal + ton terbentuk − target stok akhir). Stok akhir = stok awal + terbentuk − terjual.
Metode rata-rata tertimbang bulanan: nilai rata-rata per ton = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + ton terbentuk); nol bila pembaginya nol. Beban pokok afal = ton terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok afal. Beban pokok afal masuk beban pokok penjualan (K-37). Pendapatannya di K-15 memakai harga jual penuh, bukan NRV.
Input: L2.E3.DIO_IKUTAN (diisi langsung di engine).
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Enam bahan. Pemakaian per produk × bahan = jalur per ton masuk + jalur per ton jadi:
- **per ton masuk tahap pertama:** input produksi (K-21) × ton bahan per ton masuk × (1 − porsi broke produk itu). Bahan jalur ini:
  - kertas bekas OCC (kertas kemasan): resep OCC basah per ton masuk pulping, diisi langsung (= 1);
  - kertas roll untuk converting (karton gelombang): resep kertas roll per ton masuk = kg kertas per pcs × pcs per ton ÷ kg per ton, nol bila kg per ton nol. Kg kertas per pcs = luas per pcs × gramatur seluruh lapis × faktor take-up ÷ 1.000 (gram per kg). Untuk karton: 1,25 × 560 × 1,2 ÷ 1.000 = 0,84 kg per pcs, dan 0,84 × 1.190 ÷ 1.000 = 0,9996 ton roll per ton masuk converting. Untuk kertas kemasan luas per pcs dan seterusnya kosong, jadi nol. Tercantum sebagai pos rinci L3.PRD19.RESEP_KERTAS. Karena karton hanya melalui converting, input produksi karton = ton masuk converting;
- **broke** (porsi broke dan reject yang dikembalikan ke pulper) hanya diisi untuk kertas kemasan (3%). Broke **mengurangi** pemakaian semua bahan jalur per ton masuk produk itu (di sini hanya OCC; resep roll kertas kemasan nol); ia tidak mengubah ton masuk tahap, jam, energi, atau rendemen, dan tidak mengurangi bahan jalur per ton jadi;
- **per ton barang jadi:** volume produksi × kebutuhan per ton jadi:
  - pulp beli dan pati dan bahan kimia (kertas kemasan), diisi langsung;
  - bahan bakar boiler (kertas kemasan) = uap per ton kertas ÷ (rasio uap per ton bahan bakar × (1 − susut distribusi uap)); nol bila pembagi itu nol. Untuk kertas kemasan 2,2 ÷ (5,5 × 0,92) ≈ 0,43478 ton per ton. Karton tidak punya kebutuhan uap (kosong), jadi nol. Tercantum sebagai pos rinci L3.PRD19.BBM_TON. Bahan bakar boiler adalah **bahan** (persediaan, harga rata-rata, pembelian kena PPN), **bukan** energi proses (K-28);
  - lem tinta dan kemasan (kedua produk), diisi langsung.

Pemakaian per bahan = jumlah atas produk. Satuan semua bahan ton. Selisih pemakaian kosong (K-17).
Input: L3.PRD19.RESEP_OCC, L3.PRD19.M2_PCS, L3.PRD19.GSM_LAPIS, L3.PRD19.TAKE_UP, L3.PRD19.PCS_PER_UNIT, L3.PRD19.KG_PER_UNIT (RESEP_OCC langsung dan lima lainnya lewat resep kertas roll mengisi L2.E3.RESEP_MASUK pasangan masing-masing), L3.PRD19.PULP_TON, L3.PRD19.KIMIA_TON, L3.PRD19.UAP_TON, L3.PRD19.RASIO_UAP, L3.PRD19.SUSUT_UAP, L3.PRD19.LEM_TON (langsung atau lewat bahan bakar per ton mengisi L2.E3.RESEP_KELUAR pasangan masing-masing), L3.PRD19.BROKE_PCT (mengisi L2.E3.REWORK_PCT). Jangan mengisi L2.E3.RESEP_MASUK, L2.E3.RESEP_KELUAR, dan L2.E3.REWORK_PCT.

**K-25 Harga bahan.** Harga bahan per ton (tanpa PPN, tidak diindeks) = harga lapis khusus ÷ (1 − persen potongan lot) × (1 + skenario bahan). Bila (1 − persen potongan lot) nol, harga nol.
- kertas bekas OCC: harga landed per ton (berubah per bulan: naik di Februari, turun di Maret) dengan persen potongan lot 2%, sehingga harga bahan = harga landed ÷ 0,98 (**lebih tinggi** dari harga landed; lihat catatan di bawah);
- pulp beli, pati dan bahan kimia, bahan bakar boiler, kertas roll untuk converting, lem tinta dan kemasan: harga per ton tetap; potongan lot kosong, jadi harga bahan = harga lapis khusus.

Ton pemakaian, pembelian, dan stok bahan adalah ton **sesudah** potongan lot; potongan lot tidak dicatat sebagai pemakaian. Catatan: input "potongan harga lot" bekerja sebagai refaksi berat (ton yang dibayar lebih banyak dari ton yang diakui), bukan sebagai diskon harga; kebijakan ini menggambarkan hitungan templat apa adanya. Kertas roll untuk converting dihargai pada harga transfer yang diisi, bukan biaya kertas kemasan sendiri (K-16).
Input: L3.PRD19.HARGA_OCC, L3.PRD19.HARGA_PULP, L3.PRD19.HARGA_KIMIA, L3.PRD19.HARGA_BBM, L3.PRD19.HARGA_ROLL, L3.PRD19.HARGA_LEM (masing-masing mengisi L2.E3.HARGA_LOKAL bahannya), L3.PRD19.POTONGAN_LOT (per bahan; mengisi L2.E3.REFAKSI_PCT). Jangan mengisi L2.E3.HARGA_LOKAL dan L2.E3.REFAKSI_PCT. L2.E3.HARGA_USD kosong (K-17); L1.1.KURS tidak dipakai.

**K-26 Pembelian bahan.** Target stok akhir bahan = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu. Pembelian (ton) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian ton × harga bahan bulan itu (K-25). Hari stok OCC naik di Maret.
Input: L3.PRD19.HARI_STOK_BAHAN (per bahan dan per bulan; mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok ton awal + pembelian ton); nol bila pembaginya nol. Pemakaian Rp = pemakaian ton × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: ton **masuk** tahap × kWh listrik per ton masuk × tarif listrik per kWh × indeks inflasi × (1 + skenario energi), dijumlah atas tahap. Satu jenis energi: listrik. Kebutuhan listrik per ton masuk diisi di lapis khusus untuk pulping, mesin kertas, dan rewinding (kertas kemasan) dan converting (karton gelombang). Uap boiler bukan energi proses; bahan bakarnya adalah bahan (K-24).
Input: L3.PRD19.LISTRIK_PULP, L3.PRD19.LISTRIK_MESIN, L3.PRD19.LISTRIK_REWIND, L3.PRD19.LISTRIK_CONV (masing-masing mengisi L2.E3.ENERGI_UNIT listrik tahapnya; jangan mengisi L2.E3.ENERGI_UNIT), L3.PRD19.HARGA_LISTRIK (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

---

## E. Upah langsung dan overhead pabrik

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
| 9 | Mutu, laboratorium, sanitasi | Dasar × indeks inflasi | TETAP | volume produksi (ton jadi) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Pool 1–3 dikalikan porsi biaya bersama engine; porsi itu 1 karena paket hanya berisi satu engine. Jam orang, jam mesin, dan volume produksi per produk menurut K-22 dan K-23. Penyusutan pabrik memuat lini mesin kertas, corrugator baru (mulai Februari), dan aset hak guna gudang roll (mulai Februari).
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin, pada harga awal; ketiganya diisi di paket ini. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk dan semua tahap bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap. Ia menambah overhead per produk (K-34).

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di paket ini porsi variabel diisi untuk SDM tidak langsung, listrik pabrik, air dan utilitas, pemeliharaan mesin, dan mutu dan sanitasi.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi kapasitas normal). Utilisasi penentu memakai jam tersedia **shift dasar** (K-22), walaupun shift tambahan dibuka. Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Selain itu, bila jumlah basis alokasi suatu pool atas semua produk bernilai nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (di masukan ini tidak terjadi). Di masukan ini faktor serap di bawah 1 hanya di Januari (utilisasi converting ±0,74 terhadap kapasitas normal 0,85); Februari dan Maret faktor serap = 1 dan beban kapasitas menganggur nol.
Input: L3.PRD19.KAP_NORMAL_L3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam mesin per produk, luas per produk, atau ton jadi per produk).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool. Jam mesin karton hanya dari converting, dan jam mesin kertas kemasan dari tiga tahap pertama (K-22).

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian termasuk biaya shift tambahan, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Tidak ada penelusuran langsung per tahap, dan tidak terkena faktor serap. Karena itu biaya shift tambahan converting di Maret ikut ditanggung kertas kemasan menurut jam orangnya.
Upah harian **engine** (pos rinci L2.E3.UPAH_VARIABEL) = jam orang di tahap berbasis JAM × tarif jam harian × indeks upah × (1 + skenario upah). Pos ini **tidak** memuat biaya shift tambahan; biaya shift baru ditambahkan di lapis umum (K-52). Basis upah tiap tahap: pulping dan pembersihan stock BULANAN, mesin kertas BULANAN, rewinding dan potong JAM, converting karton gelombang JAM. Tidak ada tahap BORONG (tarif borongan kosong), jadi tidak ada upah borongan.
Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L3.PRD19.JAM_ORANG_TAHAP.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan) − kredit afal (K-23a). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari WIP produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam ton. Biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP). Jumlah upah langsung, energi proses, dan overhead per produk disebut **biaya konversi**; di TB jumlah ini dicatat sebagai pengurang beban di akun BIAYA_DISERAP (O.2). Pencatatan itu tidak mengubah biaya produksi.
Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per ton = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per ton. Susut opname = ton dihapus × biaya per ton, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − susut opname.
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kedua produk + beban kapasitas menganggur + susut opname barang jadi + beban pokok afal terjual (K-23b) + varians (nol) + pos blok yang tidak dipakai (nol, K-17).

**K-38 Lingkup engine.** Paket hanya berisi engine E3, jadi tidak ada penjualan internal, eliminasi, atau pembagian biaya bersama antar-engine: porsi biaya bersama = 1 dan porsi penjualan internal kosong. Kanal `c` engine dipakai bersama oleh lapis umum (piutang, porsi kena PPN, cadangan kerugian, komisi, pengiriman, listing).
