## B. Produksi lapangan, hak kontraktor, lifting, pendapatan, dan royalti (engine E3 dan lapis khusus PRD-57)

Urutan hitung bagian ini per bulan: produksi lapangan → produksi bagian entitas (K-10) → hak kontraktor (K-11) → lifting per jalur (K-12) → harga dan pengurang pasar domestik (K-13, K-14) → pendapatan neto (K-15) → penyesuaian hak lifting (K-16). Semua volume minyak dalam bbl dan gas dalam mmbtu (K-01). Hak, lifting, dan harga **tidak** bergantung pada stok atau biaya, jadi bagian B bisa dihitung lebih dahulu untuk ketiga bulan.

**K-10 Produksi lapangan, bagian entitas, dan boe.**
- Indeks penurunan produksi per produk bulan t = hasil kali (1 + perubahan produksi alami per bulan) dari Januari 2027 sampai dan **termasuk** bulan t (cara sama dengan indeks inflasi K-07). Perubahan diisi negatif untuk penurunan: minyak −1,5%, gas −1% per bulan; jadi Januari sudah memuat satu bulan penurunan (minyak 0,985; Februari 0,985²; Maret 0,985³).
- Produksi lapangan (seluruh peserta) bulan itu = (laju awal per hari × indeks penurunan + tambahan laju dari sumur baru dan workover bulan itu) × **hari kalender** bulan itu × (1 + skenario volume). Hari kalender, bukan hari kerja (lapangan bekerja setiap hari). Tambahan laju tidak ikut diturunkan indeks; ia diisi per bulan (minyak 150 dan 400 bbl per hari di Februari dan Maret; gas 1.500 mmbtu per hari di Maret).
- Produksi bagian entitas = produksi lapangan × hak partisipasi (60%). Pos rinci L3.PRD57.PRODUKSI_ENT.
- Produksi bagian entitas dalam boe = produksi bagian entitas ÷ satuan alami per boe (minyak 1 bbl per boe; gas 5,8 mmbtu per boe); nol bila satuan per boe nol. Pos rinci L3.PRD57.PRODUKSI_BOE. Jumlah boe kedua produk dipakai deplesi dan provisi (K-39, K-39a).

Input: L3.PRD57.LAJU_AWAL, L3.PRD57.TAMBAH_LAJU, L3.PRD57.TURUN_BULANAN, L3.PRD57.HAK_PARTISIPASI, L3.PRD57.KONV_BOE.

**K-11 Hak kontraktor atas produksi (entitlement).** Dihitung per produk atas produksi bagian entitas (K-10), dalam satuan alami. Wilayah kerja memakai dua skema sekaligus, ditimbang dengan porsi produksi di bawah skema gross split (30%).
- **Skema bagi hasil biaya pulih:**
  - volume tahap pertama = porsi tahap pertama (10%) × produksi bagian entitas;
  - volume pemulihan biaya = nilai **terkecil** dari (a) biaya yang dapat dipulihkan bulan itu (Rp, satu angka untuk blok) × porsi biaya pulih produk itu ÷ harga acuan rupiah produk itu (K-13; nol bila harga acuan rupiah nol) dan (b) batas pemulihan (90%) × (produksi bagian entitas − volume tahap pertama). Porsi biaya pulih: minyak 60%, gas 40%. Pada masukan ini batas (b) tidak pernah mengikat. Pos rinci L3.PRD57.PULIH_VOL;
  - volume ekuitas (sisa untuk dibagi) = max(0; produksi bagian entitas − volume tahap pertama − volume pemulihan biaya);
  - hak skema bagi hasil = volume pemulihan biaya + bagian kontraktor atas tahap pertama (30%) × volume tahap pertama + bagian kontraktor atas ekuitas (30%) × volume ekuitas.
- **Skema gross split:** hak = (bagian dasar + komponen variabel dan progresif) × produksi bagian entitas. Bagian dasar minyak 43% dan gas 48%; komponen minyak 5% dan gas 7%.
- **Hak kontraktor** = (1 − porsi gross split) × hak skema bagi hasil + porsi gross split × hak skema gross split. Pos rinci L3.PRD57.HAK_VOL. (Memo: hak terhadap produksi = hak ÷ produksi bagian entitas, nol bila produksi nol; sekitar 48–53%.)

Input: L3.PRD57.BIAYA_PULIH_RP, L3.PRD57.ALOK_PULIH, L3.PRD57.BATAS_PULIH_PCT, L3.PRD57.FTP_PCT, L3.PRD57.BAGIAN_KONTR_FTP, L3.PRD57.BAGIAN_KONTR_EKUITAS, L3.PRD57.BAGIAN_DASAR_GS, L3.PRD57.KOMPONEN_GS, L3.PRD57.BOBOT_GS.

**K-12 Lifting per jalur (volume jual).** Volume yang benar-benar diangkat dan diserahkan ke jalur c bulan itu = hak kontraktor produk × porsi hak yang dijual ke jalur itu × (1 + penyimpangan lifting jalur itu). Penyimpangan positif = overlifting (diangkat lebih dari hak), negatif = underlifting; penyimpangan diisi per **jalur** per bulan dan berlaku untuk produk apa pun di jalur itu. Porsi jalur: minyak 100% ke pembeli minyak mentah; gas 70% ke pembeli gas pipa dan 30% ke kargo LNG. Lifting inilah volume jual engine (pos rinci L2.E3.VOL_JUAL_BP), dasar pendapatan kotor, piutang, beban pokok, dan rencana produksi engine (K-23).
Skenario volume sudah termasuk di produksi lapangan (K-10), sehingga **tidak** dikalikan lagi di lifting (volume sebelum skenario = lifting ÷ (1 + skenario volume), lalu engine mengalikan kembali; hasil bersihnya sama dengan rumus di atas).
Input: L3.PRD57.SHARE_KANAL, L3.PRD57.DEV_LIFT (lewat lifting mengisi L2.E3.VOL_JUAL; jangan mengisi L2.E3.VOL_JUAL).

**K-13 Harga realisasi dan harga acuan rupiah.**
- Indeks eskalasi harga per produk = hasil kali (1 + eskalasi harga per bulan) dari Januari sampai dan termasuk bulan itu (gas 0,3% per bulan; minyak kosong, jadi indeks 1). Harga acuan dolar minyak diisi per bulan (72 / 75 / 74), gas tetap 6,5.
- Harga realisasi per produk × jalur (Rp per satuan alami, tanpa PPN) = harga acuan dolar × indeks eskalasi × kurs bulan itu × (1 + premi atau diskon jalur). Premi: minyak di pembeli minyak mentah −1,5%; gas di kargo LNG +8%; gas pipa tepat harga acuan. Harga realisasi adalah harga jual engine; harga jual sesudah skenario = harga realisasi × (1 + skenario harga). Pos rinci L3.PRD57.HARGA_REAL.
- Harga acuan rupiah per produk = harga acuan dolar × indeks eskalasi × kurs × (1 + skenario harga), **tanpa** premi jalur. Dipakai volume pemulihan biaya (K-11) dan royalti (K-18).

Input: L3.PRD57.HARGA_REF_USD, L3.PRD57.ESK_HARGA, L3.PRD57.PREMI_KANAL (lewat harga realisasi mengisi L2.E3.HARGA; jangan mengisi L2.E3.HARGA), L1.1.KURS.

**K-14 Pengurang kewajiban pasar domestik (DMO).** Persen pengurang per produk = porsi DMO (25%) × max(0; 1 − harga domestik dolar ÷ (harga acuan dolar × indeks eskalasi)); nol bila harga acuan dolar × indeks nol. Persen ini dicatat sebagai **klaim pelanggan** engine: klaim = pendapatan kotor × persen pengurang, mengurangi pendapatan neto (dan dasar PPN, di sini nol). Persen yang sama berlaku untuk **semua jalur** produk itu, termasuk kargo LNG dan gas pipa (lihat celah di catatan penulis). Minyak Januari = 25% × (1 − 60 ÷ 72).
Input: L3.PRD57.DMO_PCT, L3.PRD57.HARGA_DOMESTIK_USD (lewat pengurang mengisi L2.E3.KLAIM_PCT; jangan mengisi L2.E3.KLAIM_PCT).

**K-15 Pendapatan kotor dan neto.** Pendapatan kotor per produk × jalur = lifting (K-12) × harga jual sesudah skenario (K-13). Potongan dagang dan retur kosong (nol). Pendapatan neto = kotor − potongan − klaim DMO (K-14) − retur = kotor × (1 − persen DMO). Pos rinci L2.E3.PDPT_NETO. Pendapatan neto per jalur (jumlah atas produk) adalah dasar piutang (K-90); penyesuaian hak (K-16) **tidak** masuk dasar piutang.
Input: L2.E3.DISKON_PCT, L2.E3.RETUR_PCT (keduanya kosong).

**K-16 Penyesuaian hak lifting (over dan underlifting).** Pendapatan diakui menurut **hak** (metode entitlement), bukan menurut volume yang diangkat. Selisihnya dicatat lewat blok "kontrak menurut progres" engine:
- Nilai hak per jalur = jumlah atas produk dari (hak kontraktor × porsi jalur × harga jual sesudah skenario × faktor neto), dengan faktor neto = (1 − potongan) × (1 − retur) − persen DMO = 1 − persen DMO. Artinya nilai hak memakai harga dan pengurang DMO yang sama dengan lifting, tetapi volume **tanpa** penyimpangan lifting. Pos rinci L3.PRD57.NILAI_HAK. Porsi hak yang diakui = 1 (100%) setiap bulan.
- Penyesuaian hak bulan itu per jalur = nilai hak − pendapatan neto jalur itu (K-15). Underlifting memberi angka positif (pendapatan tambahan), overlifting negatif (pengurang pendapatan). Pos rinci L2.E3.PDPT_PROGRES. Penyesuaian ini masuk pendapatan bersih, **tidak** menimbulkan piutang, PPN, atau kas.
- Posisi per jalur dibawa dari bulan ke bulan: posisi neto = saldo aset kontrak bulan lalu − saldo liabilitas kontrak bulan lalu + penyesuaian bulan itu. Bila positif, seluruhnya menjadi **aset kontrak** (piutang underlifting) dan liabilitas kontrak jalur itu nol; bila negatif, nilai mutlaknya menjadi **liabilitas kontrak** (liabilitas overlifting) dan aset kontrak nol. Jadi satu jalur tidak pernah punya keduanya sekaligus. Saldo pembuka semuanya nol. Pos rinci L2.E3.SALDO_ASET_KONTRAK dan L2.E3.SALDO_LIAB_KONTRAK.
- Aset kontrak masuk aset modal kerja (K-95); liabilitas kontrak masuk liabilitas operasi lain engine (K-96). Perubahannya masuk arus kas operasi.

Input: L3.PRD57.SHARE_KANAL, L3.PRD57.DEV_LIFT (lewat nilai hak dan porsi hak mengisi L2.E3.NILAI_KONTRAK dan L2.E3.PCT_SELESAI; jangan mengisi keduanya).
Saldo awal (nol): L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK.

**K-17 Pendapatan total.** Pendapatan bersih di laporan = jumlah atas jalur dari (pendapatan neto + penyesuaian hak) = jumlah nilai hak ketiga jalur. Tidak ada produk ikutan (kondensat tidak dimodelkan; K-23a) dan tidak ada penjualan internal (porsi penjualan internal kosong), jadi tidak ada penjualan sampingan dan tidak ada eliminasi.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-18 Royalti, pungutan, dan utang royalti.** Hanya porsi produksi di bawah rezim non-bagi-hasil (30%) yang membayar royalti dan pungutan.
- Beban royalti dan pungutan bulan itu = jumlah atas produk dari (tarif royalti + tarif pungutan) × porsi rezim non-bagi-hasil × **hak kontraktor** (K-11, bukan lifting) × harga acuan rupiah (K-13, termasuk skenario harga, tanpa premi jalur dan tanpa pengurang DMO). Tarif: minyak 4% + 1%, gas 3% + 1%. Pos rinci L3.PRD57.ROYALTI_BULAN.
- Royalti adalah beban pokok penjualan bulan itu (K-37), bukan biaya produksi: tidak masuk persediaan dan tidak dikenai PPN.
- Saldo utang royalti akhir bulan = beban royalti **bulan itu** × hari bayar royalti (30) ÷ hari kalender bulan itu (tidak ditambah saldo bulan lalu; di Februari 30 ÷ 28 > 1). Selisih saldo awal + beban − saldo akhir dianggap disetor tunai bulan itu, di arus kas operasi lewat perubahan liabilitas modal kerja (K-96, K-103).

Input: L3.PRD57.TARIF_ROYALTI, L3.PRD57.TARIF_PUNGUTAN, L3.PRD57.REZIM_NON_BH (lewat royalti mengisi L2.E3.BEBAN_ROYALTI; jangan mengisi L2.E3.BEBAN_ROYALTI), L3.PRD57.HARI_BAYAR_ROY (mengisi L2.E3.HARI_BAYAR_ROYALTI; jangan mengisi L2.E3.HARI_BAYAR_ROYALTI).
Saldo awal: L2.E3.SALDO_UTANG_ROYALTI.

**K-19 Ambil-atau-bayar gas pipa (memo; tidak membukukan apa pun).** Gas terserah ke pembeli pipa = lifting gas ke pembeli gas pipa (K-12). Kekurangan serah = max(0; volume kontrak harian × hari kalender × persentase ambil-atau-bayar (90%) − gas terserah). Tagihan ambil-atau-bayar = kekurangan serah × harga jual gas pipa sesudah skenario (K-13, sebelum pengurang DMO). Saldo liabilitas ambil-atau-bayar menurut model = saldo bulan lalu + tagihan − (gas susulan diambil + gas susulan kedaluwarsa) × harga jual gas pipa. Semua ini hanya memo dan cek: liabilitas di neraca adalah **uang muka pelanggan** jalur gas pipa yang diisi di lapis umum (K-93). Pada masukan ini uang muka pelanggan diisi sama dengan saldo model, sehingga cek selisihnya nol. Nilai kalor gas hanya dipakai cek berita acara (bulan aktual).
Input: L3.PRD57.DCQ_HARIAN, L3.PRD57.TOP_PCT, L3.PRD57.PULIH_TOP_VOL, L3.PRD57.LAPSE_TOP_VOL, L3.PRD57.NILAI_KALOR (semuanya memo).
Saldo awal (memo): L3.PRD57.SALDO_TOP.

**K-19a Blok engine yang tidak dipakai bisnis ini.** Cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya, harga bahan dalam USD, refraksi bahan, susut opname barang jadi, produk ikutan, tarif borongan, bahan masuk per unit input (resep masuk), bahan kembali ke proses (rework), selisih pemakaian bahan, beban penjualan khusus engine, shift tambahan, hak ambil-atau-bayar bahan, dan tanda "produk tidak melalui tahap": semuanya netral karena inputnya kosong. Bila tanda "tidak melalui tahap" diisi YA untuk suatu produk dan tahap, produk itu tidak masuk tahap tersebut (satuan masuk, jam, dan energi tahap itu nol) dan rendemennya di tahap itu dianggap 1; di paket ini kedua produk melewati kedua tahap. Blok "kontrak menurut progres" **dipakai** untuk penyesuaian hak (K-16); aset tetap yang dikelola engine (aset minyak dan gas, K-39), provisi yang dikelola engine (pembongkaran, K-39a), dan royalti (K-18) juga dipakai. Hak ambil-atau-bayar bahan (pembayaran kepada pemasok atas bahan yang belum diambil) juga kosong. Bila diisi: saldo hak = saldo bulan lalu + pembayaran − pemakaian − bagian yang hangus, dan disajikan sebagai aset operasi lain engine (K-95), bukan aset tetap; pemakaian dan bagian yang hangus masuk beban pokok (K-37), tetapi bukan penyusutan atau deplesi (K-101); pembayarannya arus kas operasi dan masuk dasar PPN masukan bulan itu (K-81) tanpa menimbulkan utang. Blok ini sisi pembelian; ambil-atau-bayar gas pipa di K-19 adalah sisi penjualan dan tidak mengisinya.
Input: L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.HARGA_USD, L2.E3.REFAKSI_PCT, L2.E3.PENGHAPUSAN_PCT, L2.E3.KOEF_IKUTAN, L2.E3.HARGA_IKUTAN, L2.E3.BIAYA_IKUTAN_PCT, L2.E3.DIO_IKUTAN, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L2.E3.RESEP_MASUK, L2.E3.REWORK_PCT, L2.E3.SELISIH_PAKAI, L2.E3.BEBAN_JUAL_LAIN, L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR, L2.E3.HC_HARIAN, L2.E3.TIDAK_LEWAT, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN, L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN, L2.E3.SALDO_HAK_BAHAN.

---

## C. Fasilitas, rendemen, dan rencana produksi engine

**K-20 Jam tersedia fasilitas.** Dua tahap berurutan dari hulu: angkat sumur dan pemisahan, lalu pengolahan fasilitas dan titik serah. Jam tersedia per tahap = hari kerja (K-05; hari libur 0, jadi sama dengan hari kalender) × jumlah giliran per hari (3) × jam per giliran (8) × jumlah jalur fasilitas (1) × (1 − porsi waktu henti tahap itu). Henti tahap angkat 4% tetap; henti tahap fasilitas 5% / 12% / 5% (perawatan besar Februari).
Input: L3.PRD57.LINI_FAS, L3.PRD57.SHIFT_FAS, L3.PRD57.JAM_SHIFT_FAS, L3.PRD57.HENTI_FAS (masing-masing mengisi L2.E3.LINI, L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.HENTI_PCT; jangan mengisi keempat baris engine itu).
Input yang hanya dipakai cek kapasitas dan cek jumlah orang (tidak memengaruhi laporan): kapasitas fasilitas per jam (450 "satuan gabungan" per jam di kedua tahap; cek kapasitas menjumlah bbl dan mmbtu) dan orang per jalur: L3.PRD57.KAP_JAM_FAS (mengisi L2.E3.KAP_JAM; jangan mengisi L2.E3.KAP_JAM), L2.E3.ORANG_PER_LINI.

**K-21 Alur volume antartahap dan rendemen.** Rendemen tahap = satuan keluar ÷ satuan masuk tahap itu. Satuan keluar tahap terakhir = volume produksi engine (K-23). Satuan masuk tahap s = volume produksi ÷ hasil kali rendemen semua tahap dari s sampai tahap terakhir (termasuk s). Rendemen: tahap angkat 1 untuk kedua produk; tahap fasilitas minyak 0,995 dan gas 0,96 (susut gas bakar dan suar). Rendemen kosong dianggap 1. Tidak ada produk ikutan, jadi 1 − rendemen seluruhnya susut (memo). Pos rinci L2.E3.INPUT_STASIUN.
Input: L2.E3.REND_PCT (diisi langsung di engine).

**K-22 Jam fasilitas, jam orang, utilisasi.** Jam fasilitas (jam mesin) per tahap = jumlah atas produk dari satuan **masuk** tahap × jam fasilitas per satuan (minyak 0,012 dan 0,010; gas 0,0011 dan 0,0013 jam per satuan di tahap angkat dan fasilitas). Jam orang dihitung dengan cara yang sama memakai jam orang per satuan masuk (minyak 0,004 dan 0,003; gas 0,0004 dan 0,0005). Utilisasi tahap = jam fasilitas ÷ jam tersedia (K-20), nol bila jam tersedia nol, tidak dibatasi 1. Utilisasi penentu = utilisasi tertinggi kedua tahap (di masukan ini tahap fasilitas di ketiga bulan). Jam fasilitas dan jam orang **per produk** = jumlah atas kedua tahap (pos rinci L2.E3.JAM_ORANG_P).
Input: L3.PRD57.JAM_FAS_UNIT (mengisi L2.E3.JAM_MESIN_UNIT; jangan mengisi L2.E3.JAM_MESIN_UNIT), L2.E3.JAM_ORANG_UNIT (diisi langsung).

**K-22a Shift tambahan dan kebutuhan operator.** Shift cadangan kosong (fasilitas sudah 24 jam), jadi tidak ada shift tambahan dan biaya shift nol di semua bulan. Kebutuhan operator per tahap = orang per jalur × jalur × (giliran dasar + shift tambahan) = 18 dan 15 orang; jumlahnya (33) hanya dipakai cek jumlah orang lapis umum (40 orang LANGSUNG, cek nol).

**K-23 Rencana produksi engine (stok tangki).** Volume jual engine adalah **lifting** (K-12), bukan produksi bagian entitas; volume produksi engine diturunkan dari lifting dan stok tangki:
- target stok akhir per produk = lifting produk itu bulan berikut (semua jalur, K-03) × hari stok di tangki penimbunan ÷ hari kalender **bulan itu**. Hari stok minyak 12; gas kosong (tidak disimpan), jadi target gas nol;
- volume produksi engine = lifting bulan itu + target stok akhir − stok awal, minimal nol (tidak ada penghapusan stok). Untuk gas volume produksi = lifting gas;
- stok akhir = stok awal + volume produksi − lifting.

Januari dibuka dengan stok minyak 28.000 bbl, sehingga produksi minyak engine Januari rendah. Volume produksi engine **tidak** sama dengan produksi bagian entitas (K-10) dan tidak dicocokkan dengannya. Pos rinci L2.E3.VOL_PROD.
Input: L3.PRD57.DIO_STOK (mengisi L2.E3.DIO_JADI; jangan mengisi L2.E3.DIO_JADI).
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan.** Tidak ada (dimensi produk ikutan tanpa anggota). Kredit produk ikutan, penjualan sampingan, dan persediaan produk ikutan semuanya nol.

---

## D. Bahan, jasa angkat, dan energi

**K-24 Pemakaian bahan.** Dua bahan engine, keduanya dipakai **per satuan keluar** (volume produksi engine, K-23): bahan kimia produksi (minyak 0,8; gas 0,02 satuan per satuan produksi) dan jasa angkat dan perawatan sumur (minyak 1; gas 0,17 satuan jasa per satuan produksi). Pemakaian per produk = volume produksi × pemakaian per satuan; pemakaian per bahan = jumlah atas produk (pos rinci L2.E3.PAKAI_M). Tidak ada bahan per satuan masuk, rework, atau selisih pemakaian (K-19a).
Input: L3.PRD57.RESEP_KIMIA, L3.PRD57.RESEP_JASA (mengisi L2.E3.RESEP_KELUAR bahannya; jangan mengisi L2.E3.RESEP_KELUAR).

**K-25 Harga bahan.** Harga per satuan (tanpa PPN, tidak diindeks) = harga bahan kimia (45.000) atau tarif jasa angkat dan perawatan (90.000) × (1 + skenario bahan). Tidak ada refraksi dan harga USD.
Input: L3.PRD57.HARGA_KIMIA, L3.PRD57.TARIF_JASA (mengisi L2.E3.HARGA_LOKAL bahannya; jangan mengisi L2.E3.HARGA_LOKAL).

**K-26 Pembelian dan stok bahan.** Target stok akhir (satuan) = pemakaian bahan itu **bulan berikut** (K-03) × hari stok bahan ÷ hari kalender bulan itu. Hari stok bahan kimia 30; jasa kosong (jasa tidak disimpan; target nol, stok dan saldo awal nol). Pembelian (satuan) = max(0; pemakaian + target stok akhir − stok awal). Pembelian (Rp) = pembelian satuan × harga bahan bulan itu (pos rinci L2.E3.BELI_RP). Stok akhir = stok awal + pembelian − pemakaian. Pembelian bahan masuk dasar PPN masukan (K-81; tarif efektif nol) dan utang usaha bahan (K-91).
Input: L2.E3.DIO_BAHAN.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian); nol bila pembaginya nol. Biaya bahan per produk = pemakaian produk itu × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian Rp − pemakaian × harga rata-rata (pos rinci L2.E3.SALDO_BAHAN). Untuk jasa, harga rata-rata = tarif bulan itu dan saldo akhir nol.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: satuan **masuk** tahap (K-21) × pemakaian energi per satuan masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi. Di paket ini hanya dua sel yang terisi: listrik fasilitas di tahap angkat sumur (minyak 12, gas 0,6 kWh per satuan; harga 1.500 per kWh) dan gas bakar fasilitas di tahap pengolahan fasilitas (minyak 0,08, gas 0,015 satuan energi per satuan; harga 100.000). Harga energi diisi pada tingkat harga Desember 2026 dan diindeks inflasi (K-07). Pos rinci L2.E3.ENERGI.
Input: L3.PRD57.LISTRIK_UNIT, L3.PRD57.GAS_BAKAR_UNIT (mengisi L2.E3.ENERGI_UNIT sel tahap dan energinya; jangan mengisi L2.E3.ENERGI_UNIT), L3.PRD57.HARGA_LISTRIK, L3.PRD57.HARGA_GAS_BAKAR (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

---

## E. Upah langsung, overhead lapangan, aset minyak dan gas, provisi, dan operasi bersama

**K-29 Pool overhead (lapangan).** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan pabrik | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | jam fasilitas |
| 4 | Listrik pabrik | Bagian dasar: listrik dan utilitas tetap fasilitas × indeks inflasi × (1 + skenario energi) | SEMI | jam fasilitas |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam fasilitas |
| 6 | Pemeliharaan mesin | Bagian dasar: **perawatan besar dan workover yang dibebankan** × indeks inflasi | SEMI | jam fasilitas |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Keamanan, logistik, dan kamp lokasi × indeks inflasi | TETAP | jam orang |
| 9 | Mutu, laboratorium, sanitasi | Uji sumur, kalibrasi meter, dan laboratorium × indeks inflasi | TETAP | volume produksi engine |
| 10 | Asuransi pabrik | Asuransi aset produksi × indeks inflasi | TETAP | jam fasilitas |

- Perawatan besar dan workover bulan itu (1,5 / 4 / 2 M) dipecah: bagian dikapitalisasi = perawatan × porsi yang menambah umur atau kapasitas (40%), masuk belanja aset minyak dan gas (K-39); bagian dibebankan = perawatan × (1 − 40%) menjadi bagian dasar pool 6, **lalu tetap diindeks inflasi** seperti dasar pool lain.
- Pool 1–3 dikalikan porsi biaya bersama engine (= 1). Penyusutan pabrik memuat kendaraan dan alat berat lapangan, perangkat lunak reservoir (siap pakai Februari), dan aset hak guna kantor pusat sewaan (bertujuan PABRIK, mulai Februari). Deplesi aset minyak dan gas **bukan** bagian pool ini (K-39).
- Luas per produk: minyak 6, gas 4.

Input: L3.PRD57.LISTRIK_FAS (mengisi L2.E3.POOL_LISTRIK_DASAR), L3.PRD57.PERAWATAN_TOTAL, L3.PRD57.KAPITAL_PCT (lewat bagian dibebankan mengisi L2.E3.POOL_PEML_MESIN_DASAR), L3.PRD57.KEAMANAN_LOKASI (mengisi L2.E3.POOL_RT_PABRIK_DASAR), L3.PRD57.UJI_METER (mengisi L2.E3.POOL_MUTU_DASAR), L3.PRD57.ASURANSI_ASET (mengisi L2.E3.POOL_ASURANSI_PABRIK_DASAR); jangan mengisi kelima baris engine itu. Diisi langsung di engine: L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam fasilitas pada harga awal (400.000; 30.000; 500.000). Bagian mengikuti kegiatan pool itu = tarif × jumlah jam fasilitas semua produk dan kedua tahap bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam fasilitas produk terhadap jumlah jam fasilitas semua produk, seluruhnya variabel, tanpa faktor serap (pos rinci L2.E3.OVH_GERAK).

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Porsi variabel: SDM tidak langsung 10%, listrik pabrik 60%, air dan utilitas 50%, pemeliharaan mesin 50%, mutu dan sanitasi 20%; pool lain seluruhnya tetap.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi normal fasilitas (85%)). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Selain itu, bila jumlah basis alokasi suatu pool atas semua produk bernilai nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (di masukan ini tidak terjadi). Di masukan ini faktor serap di bawah 1 hanya di Januari; Februari dan Maret faktor serap = 1 (utilisasi di atas 85%) dan beban kapasitas menganggur nol.
Input: L3.PRD57.KAP_NORMAL_FAS (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam fasilitas per produk, luas per produk, atau volume produksi engine per produk).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya overhead per produk (pos rinci L2.E3.OVH_PRODUK).

Tidak ada alokasi bertahap antarpool. Energi proses, bahan, upah langsung, royalti, deplesi, dan provisi tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, THR, bonus, BPJS; upah harian dan borongan nol) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (kedua tahap) terhadap jumlah jam orang semua produk (pos rinci L2.E3.UPAH_PRODUK). Tidak terkena faktor serap.
Upah harian dan borongan engine = (jam orang di tahap berbasis JAM × tarif jam harian + satuan keluar tahap berbasis BORONG × tarif borongan) × indeks upah × (1 + skenario upah). Kedua tahap berbasis BULANAN, jadi upah harian dan borongan engine **nol** dan tidak ada biaya shift tambahan; tarif jam harian lapis umum tidak terpakai.
Input: L2.E3.BASIS_UPAH (BULANAN di kedua tahap), L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27, kedua bahan) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32) − kredit produk ikutan (nol). Royalti, deplesi, dan penambahan provisi **tidak** termasuk (K-37). Pos rinci L2.E3.BIAYA_PROD. Jumlah upah langsung + energi proses + overhead per produk disebut **biaya konversi**; di TB jumlah itu juga dicatat di akun `BIAYA_DISERAP` (O.2). Pencatatan ini tidak mengubah biaya produksi. Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses ÷ hari kalender bulan itu (minyak 1 hari; gas kosong, jadi nol). Biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP).
Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi (stok tangki): rata-rata tertimbang bulanan.** Biaya per satuan = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok awal + volume produksi engine); nol bila pembaginya nol (pos rinci L2.E3.HPP_UNIT). Beban pokok produk = lifting produk (semua jalur) × biaya per satuan (pos rinci L2.E3.HPP). Saldo akhir = saldo awal + biaya selesai − beban pokok (pos rinci L2.E3.SALDO_JADI). Tidak ada penghapusan stok.
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kedua produk (K-35) + beban kapasitas menganggur (K-31) + **deplesi, penghapusan sumur kering, dan penurunan nilai (K-39) + penambahan provisi pembongkaran (K-39a) + royalti dan pungutan (K-18)** + varians (nol) + pos blok yang tidak dipakai (nol, K-19a). Ketiga pos tebal itu dibebankan langsung bulan itu, tidak lewat persediaan. Sumur eksplorasi kering yang dihapus (Februari) karena itu tampil di beban pokok, bukan di beban usaha lain.

**K-38 Lingkup engine.** Paket hanya berisi engine E3, jadi tidak ada penjualan internal, eliminasi, atau pembagian biaya bersama antar-engine: porsi biaya bersama = 1 dan porsi penjualan internal kosong. Jalur `c` engine dipakai bersama oleh lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, uang muka pelanggan).

**K-39 Aset minyak dan gas, deplesi, penghapusan sumur, dan penurunan nilai.** Aset minyak dan gas adalah aset tetap yang dikelola engine (terpisah dari register aset tetap lapis umum K-60, dan tidak masuk pool penyusutan pabrik). Saldonya terdiri dari tiga komponen; urutan hitung per bulan:
1. Biaya sumur pengembangan = (hari pengeboran + hari waktu tidak produktif) × tarif harian rig + jasa, casing, lumpur, dan komplesi.
2. Belanja aset minyak dan gas bulan itu = biaya eksplorasi + biaya sumur pengembangan + belanja fasilitas produksi dan pipa + perawatan besar yang dikapitalisasi (K-29). Dibayar tunai bulan itu (tanpa utang), disajikan di arus kas investasi (K-103), masuk dasar PPN masukan (K-81) tanpa menimbulkan utang lain-lain. Pos rinci L3.PRD57.CAPEX_TOTAL.
3. Komponen **eksplorasi dan evaluasi**: saldo akhir = saldo awal + biaya eksplorasi − sumur kering dihapus − pemindahan aset eksplorasi (Maret 12 M). Pos rinci L3.PRD57.SALDO_EE.
4. Komponen **dalam penyelesaian**: saldo akhir = saldo awal + biaya sumur pengembangan − sumur sukses dipindah (Maret 40 M).
5. Tarif deplesi per boe = (saldo komponen dideplesi **awal bulan** + pemindahan aset eksplorasi + sumur sukses dipindah + belanja fasilitas + perawatan dikapitalisasi, semuanya bulan itu) ÷ jumlah cadangan terbukti dikembangkan awal bulan kedua produk (boe, diisi per bulan). Pos rinci L3.PRD57.TARIF_DEPLESI. Pembagi ini tidak dijaga (bagian P(b)).
6. Deplesi satuan produksi = tarif deplesi × jumlah produksi bagian entitas dalam boe kedua produk (K-10; **produksi**, bukan lifting).
7. Penurunan nilai: nol bila nilai terpulihkan kosong (seperti di masukan ini). Bila diisi: max(0; saldo aset minyak dan gas awal bulan + belanja bulan itu − deplesi satuan produksi − sumur kering dihapus − nilai terpulihkan).
8. Beban bulan itu = deplesi satuan produksi + sumur kering dihapus (Februari 10 M) + penurunan nilai. Pos rinci L3.PRD57.DEPLESI_BULAN. Seluruhnya beban pokok penjualan (K-37), termasuk penyusutan total untuk EBITDA dan arus kas operasi (K-101, K-103), dan tidak termasuk beban penyusutan aset tetap lapis umum.
9. Komponen **dideplesi**: saldo akhir = saldo awal + pemindahan aset eksplorasi + sumur sukses dipindah + belanja fasilitas + perawatan dikapitalisasi − deplesi satuan produksi − penurunan nilai. Pos rinci L3.PRD57.SALDO_DEPL.
10. Saldo aset minyak dan gas (neraca) = saldo awal + belanja (langkah 2) − beban (langkah 8) = jumlah ketiga komponen (cek komponen nol).

Input: L3.PRD57.BIAYA_EKSPLORASI, L3.PRD57.HARI_BOR, L3.PRD57.HARI_NPT, L3.PRD57.TARIF_RIG, L3.PRD57.JASA_MATERIAL_SUMUR, L3.PRD57.CAPEX_FASILITAS, L3.PRD57.PERAWATAN_TOTAL, L3.PRD57.KAPITAL_PCT (lewat belanja mengisi L2.E3.CAPEX_ASET_LAIN; jangan mengisi L2.E3.CAPEX_ASET_LAIN), L3.PRD57.HAPUS_SUMUR, L3.PRD57.PINDAH_EE, L3.PRD57.PINDAH_AID, L3.PRD57.CAD_DEV_AWAL, L3.PRD57.NILAI_PULIH (kosong) (lewat beban mengisi L2.E3.DEPLESI_ASET_LAIN; jangan mengisi L2.E3.DEPLESI_ASET_LAIN).
Saldo awal: L2.E3.SALDO_ASET_LAIN, L3.PRD57.SALDO_EE, L3.PRD57.SALDO_AID, L3.PRD57.SALDO_DEPL (ketiga komponen berjumlah sama dengan saldo aset minyak dan gas).

**K-39a Provisi pembongkaran dan restorasi, dan akresi.** Provisi yang dikelola engine (terpisah dari provisi umum lapis umum K-67).
- Estimasi pembongkaran nilai kini = estimasi biaya pembongkaran × faktor nilai kini (420 M × 0,333333333333).
- Penambahan provisi per boe = max(0; estimasi nilai kini − saldo provisi **awal bulan**) ÷ jumlah cadangan terbukti dikembangkan awal bulan kedua produk (boe).
- Penambahan provisi bulan itu = penambahan per boe × jumlah produksi bagian entitas dalam boe (sama dengan K-39 langkah 6). Dibebankan langsung ke beban pokok penjualan (K-37). Pos rinci L3.PRD57.PROVISI_BULAN.
- Akresi bulan itu = saldo provisi **awal bulan** × tarif pelepasan diskonto per bulan (0,6%). Disajikan di beban keuangan (K-100), bukan beban pokok.
- Realisasi biaya pembongkaran (Februari 1,5 M) mengurangi saldo provisi; kas keluarnya masuk arus kas operasi lewat perubahan liabilitas modal kerja (K-103); tanpa PPN.
- Saldo akhir = saldo awal + penambahan + akresi − realisasi (pos rinci L2.E3.SALDO_PROVISI_LAIN). Masuk liabilitas modal kerja sebagai liabilitas operasi lain engine (K-96). Penambahan dan akresi nonkas.
- Memo: kebutuhan dana pemulihan = porsi wajib didanai (50%) × saldo provisi akhir; ini **tidak** membukukan kas dibatasi. Kas dibatasi di neraca adalah isian lapis umum (K-68); di masukan ini diisi sama dengan kebutuhan dana, sehingga cek selisihnya nol.

Input: L3.PRD57.ESTIMASI_BONGKAR, L3.PRD57.FAKTOR_NK (lewat penambahan mengisi L2.E3.BEBAN_PROVISI; jangan mengisi L2.E3.BEBAN_PROVISI), L3.PRD57.TARIF_AKRESI (lewat akresi mengisi L2.E3.AKRESI_LAIN; jangan mengisi L2.E3.AKRESI_LAIN), L3.PRD57.REALISASI_BONGKAR (mengisi L2.E3.REALISASI_PROVISI; jangan mengisi L2.E3.REALISASI_PROVISI), L3.PRD57.PORSI_DANA (memo).
Saldo awal: L2.E3.SALDO_PROVISI_LAIN, L3.PRD57.ESTIMASI_NK (memo, untuk perubahan estimasi).

**K-39b Operasi bersama: tagihan mitra (dana talangan).** Entitas adalah operator yang membayar seluruh biaya blok lalu menagih bagian mitra.
- Biaya sendiri operasi bersama = jumlah biaya produksi kedua produk (K-34) + belanja aset minyak dan gas (K-39 langkah 2).
- Bagian mitra = biaya sendiri × (1 − hak partisipasi) ÷ hak partisipasi.
- Tagihan mitra bersih = bagian mitra × (1 − porsi yang sudah diterima lewat cash call (85%)). Pos rinci L3.PRD57.TALANGAN_MITRA. Tagihan ini menjadi "dana talangan" lapis umum.
- Saldo piutang operasi bersama (lapis umum) = tagihan mitra bersih bulan itu × hari tagih mitra (30) ÷ hari kalender bulan itu (tidak ditambah saldo bulan lalu). Masuk aset modal kerja (K-95); perubahannya masuk arus kas operasi. Tagihan mitra tidak memengaruhi laba rugi dan tidak dikenai PPN.
- Memo: piutang operasi bersama = max(0; saldo itu), utang operasi bersama = max(0; −saldo), cadangan kerugian kredit mitra = 2% × piutang operasi bersama. Cadangan ini **tidak** dibukukan (bukan bagian cadangan kerugian piutang K-90).

Input: L3.PRD57.CASH_CALL_PCT (lewat tagihan mitra mengisi L1.14.TALANGAN; jangan mengisi L1.14.TALANGAN), L3.PRD57.HARI_TAGIH_MITRA (mengisi L1.14.HARI_TAGIH_TALANGAN; jangan mengisi L1.14.HARI_TAGIH_TALANGAN), L3.PRD57.ECL_PCT (memo).
Saldo awal: L1.14.PIUTANG_TALANGAN.
