## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` di `POS-RINCI.csv` berarti m² setara untuk pos E3 dan buah untuk pos E2.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD15.HARGA_SERI | Harga daftar ubin per m² per produk (K-10) = harga dasar seri × (1 + premi seri), sama untuk semua kanal; **sebelum** skenario harga dan **sebelum** potongan program dagang, jadi tidak sama dengan harga transfer neto 49.600. |
| L3.PRD15.REND_SORTIR | Rendemen tahap sortir per produk ubin (K-21) = 1 − grade kedua − afal − regrind − sampel uji; **tidak** memasukkan grade kedua dan afal sebagai keluaran bagus. |
| L3.PRD15.REWORK_E3 | Porsi daur ulang bahan body per produk ubin (K-24) = reject mentah × porsi dikembalikan ke silo + porsi regrind sortir; **tidak** mengurangi glasir, tinta, dan kemasan. |
| L3.PRD15.HARGA_LANDED_E3 | Harga landed per satuan bahan ubin (K-25 butir 1) = harga pesanan + ongkos − potongan × porsi lot dipotong; **sebelum** dibagi (1 − susut terima) dan sebelum skenario bahan, jadi tidak sama dengan harga bahan E3. |
| L3.PRD15.HARGA_LANDED_E2 | Harga landed per satuan bahan sanitasi (K-125 butir 1) = (harga pesanan + ongkos − potongan × porsi lot dipotong) ÷ (1 − susut terima); **sudah** dibagi susut, tetapi **tidak** dikali skenario bahan dan tidak diindeks. |
| L3.PRD15.RESEP_CETAKAN | Cetakan gips per unit dituang (K-124) = 1 ÷ umur cetakan dalam tuang; **sebelum** dikurangi porsi daur ulang slip dan **tidak** dikali selisih pemakaian. |
| L2.E3.PDPT_NETO | Pendapatan neto E3 per produk dan kanal (K-14): kotor − potongan − klaim − retur, **termasuk** kanal transfer ke lini sanitasi; **tidak** dikurangi eliminasi dan tidak termasuk penjualan ikutan. |
| L2.E3.VOL_PROD | Volume produksi ubin grade utama per produk dalam m² (K-23) = jual (semua kanal) + target stok − stok awal, minimal nol; **tidak** termasuk grade kedua, afal, dan m² yang hilang di rendemen. |
| L2.E3.INPUT_UNIT | Input produksi per produk ubin (K-21): m² masuk tahap giling dan spray dryer; **termasuk** m² yang kemudian menjadi ikutan, regrind, sampel, dan susut, dan **tidak** dikali porsi daur ulang atau selisih pemakaian. |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara lima tahap E3 (K-22), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E3.BIAYA_SHIFT | Biaya shift tambahan per tahap E3 (K-22a) = shift dibuka × biaya per shift × indeks upah; **tidak** termasuk upah harian dan borongan E3. |
| L2.E3.UPAH_VARIABEL | Upah harian dan borongan E3 (K-33 butir 1): jam orang tahap JAM × tarif jam + m² keluar tahap BORONG × 450, × indeks upah; **tidak** termasuk biaya shift tambahan (K-22a) dan tidak termasuk upah harian E2. |
| L2.E3.BELI_RP | Nilai pembelian bahan E3 per bahan (K-26) = satuan dibeli × harga bahan (sesudah dibagi susut terima), tanpa PPN; **tidak** dikurangi penjualan internal (pengurangan itu baru di lapis umum, K-142). |
| L2.E3.ENERGI | Biaya energi proses per produk ubin (K-28), dari m² **masuk** tahap, diindeks inflasi; **tidak** termasuk pool listrik pabrik (pool 4) dan bagian mengikuti kegiatannya. |
| L2.E3.VOL_IKUTAN | M² ikutan terbentuk per ikutan (K-23a) = jumlah atas produk dari m² masuk sortir × porsi ikutan; **tidak** termasuk regrind dan sampel uji, dan tidak sama dengan m² ikutan terjual. |
| L2.E3.KREDIT_IKUTAN | Kredit ikutan per produk ubin (K-23a) = jumlah atas grade kedua dan afal dari m² ikutan produk itu × nilai realisasi neto; **tidak** memakai harga jual penuh dan **tidak** sama dengan pendapatan ikutan. |
| L2.E3.PDPT_IKUTAN | Penjualan ikutan per ikutan (K-15) = m² terjual × harga jual ikutan penuh; **tidak** dikurangi beban olah dan jual (beban itu di beban penjualan). |
| L2.E3.HPP_IKUTAN | Beban pokok ikutan terjual per ikutan (K-23b) = m² terjual × nilai rata-rata tertimbang persediaan ikutan; **tidak** sama dengan kredit ikutan bulan itu. |
| L2.E3.IDLE | Beban kapasitas menganggur E3 (K-31, K-32): bagian tetap pool E3 yang tidak terserap ditambah pool tanpa basis; **tidak** termasuk beban kapasitas menganggur E2. |
| L2.E3.OVH_PRODUK | Overhead per produk ubin (K-32): alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-29a); **tidak** termasuk beban kapasitas menganggur, energi proses, dan upah langsung. |
| L2.E3.UPAH_PRODUK | Upah langsung per produk ubin (K-33 butir 2) = biaya SDM LANGSUNG seluruhnya × 0,6 menurut jam orang, **termasuk** 60% upah harian, borongan, dan biaya shift kedua engine; **tidak** termasuk bagian 40% yang dipikul E2. |
| L2.E3.HPP_UNIT | Biaya rata-rata per m² ubin jadi (K-35), dari saldo barang jadi awal + biaya selesai sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan beban pokok ikutan. |
| L2.E3.HPP | Beban pokok per produk ubin (K-35) = volume jual semua kanal × biaya rata-rata per m², **termasuk** m² yang dijual ke lini sanitasi; **tidak** dikurangi eliminasi. |
| L2.E3.IF_PDPT_INTERNAL | Penjualan internal E3 (K-142) = pendapatan neto E3 kanal transfer × 1; **tidak** termasuk penjualan ikutan dan tidak termasuk kanal lain. |
| L2.E3.IF_HPP | Beban pokok E3 yang dikirim ke lapis umum (K-37) = beban pokok produk + beban kapasitas menganggur E3 + beban pokok ikutan; **sebelum** eliminasi penjualan internal. |
| L2.E2.PDPT_NETO | Pendapatan neto E2 per produk dan kanal (K-114): kotor − potongan − klaim − retur; **tidak** termasuk penjualan KW. |
| L2.E2.VOL_PROD | Volume produksi sanitasi jadi per produk dalam buah (K-123); **tidak** termasuk unit reject di stasiun, juga yang dijual sebagai KW. |
| L2.E2.INPUT_STASIUN | Unit masuk per produk dan stasiun E2 (K-121a); **tidak** sama dengan unit keluar stasiun (unit masuk stasiun berikutnya). |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara lima stasiun E2 (K-122), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun E2 (K-122a) = shift dibuka × biaya per shift × indeks upah; **tidak** termasuk upah harian dan borongan E2. |
| L2.E2.SHIFT_PRODUK | Biaya shift E2 yang dibebankan ke produk (K-133 butir 2), menurut porsi jam mesin produk di stasiun yang membuka shift; **tidak** dibagi menurut jam orang dan tidak termasuk biaya shift E3. |
| L2.E2.UPAH_VARIABEL | Upah harian dan borongan E2 (K-133 butir 1, jumlah atas produk): jam orang stasiun JAM × tarif jam + unit keluar slip casting × 9.000, × indeks upah; **tidak** termasuk biaya shift tambahan dan tidak termasuk upah harian E3. |
| L2.E2.UPAH_PRODUK | Upah langsung per produk sanitasi (K-133) = butir 1 + butir 2 + butir 3; jumlahnya = biaya SDM LANGSUNG × 0,4, **termasuk** 40% upah harian, borongan, dan biaya shift E3 lewat butir 3. |
| L2.E2.PAKAI_M | Pemakaian per bahan E2 dalam satuan bahan (K-124) = jumlah atas produk dari (input produksi × resep × (1 − daur ulang slip), atau volume produksi × resep untuk ubin lantai) × (1 + selisih); **tidak** termasuk target stok. |
| L2.E2.BELI_RP | Nilai pembelian bahan E2 per bahan (K-126) = satuan dibeli × harga landed × (1 + skenario bahan), tanpa PPN, **termasuk** ubin lantai yang dibeli dari lini ubin; **tidak** dikurangi penjualan internal. |
| L2.E2.ENERGI | Biaya energi proses per produk sanitasi (K-128), dari unit **keluar** stasiun, diindeks inflasi; **tidak** termasuk pool listrik pabrik E2. |
| L2.E2.PDPT_GRADE2 | Penjualan produk KW per produk (K-115) = (input produksi − volume produksi) × porsi KW × harga bersih KW; **tidak** mengurangi biaya produksi dan **tidak** termasuk penjualan ikutan ubin. |
| L2.E2.OVH_PRODUK | Overhead per produk sanitasi (K-132): alokasi sepuluh pool E2 + bagian mengikuti kegiatan E2; **tidak** termasuk energi proses dan upah langsung. |
| L2.E2.HPP_UNIT | Biaya rata-rata per buah sanitasi jadi (K-135), sesudah perubahan barang dalam proses, **termasuk** ubin lantai pada harga transfer untuk paket; **tidak** termasuk beban kapasitas menganggur. |
| L2.E2.HPP | Beban pokok per produk sanitasi (K-135) = volume jual × biaya rata-rata per buah; **tidak** dikurangi eliminasi. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi; horizon dalam satu tahun). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif. Pendapatan bersaldo kredit, kecuali akun potongan, klaim, dan retur yang bersaldo debit.

TB **tidak** memuat eliminasi penjualan internal: akun penjualan, potongan, dan beban pokok dicatat sebelum eliminasi (K-142), dan akun eliminasi tidak terisi.

Gaji, upah, penyusutan, overhead, dan energi dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke produk masuk persediaan, lalu menjadi beban pokok per produk. Akun `BIAYA_DISERAP` adalah pengurang beban yang mencegah biaya itu tercatat dua kali:
- Isi per bulan = jumlah atas semua produk **kedua engine** dari biaya konversi: upah langsung per produk (K-33 butir 2, K-133) + energi proses per produk (K-28, K-128) + overhead per produk (K-32, K-132, termasuk bagian mengikuti kegiatan K-29a, K-129a).
- Tidak termasuk: biaya bahan, kredit ikutan (biaya konversi E3 **tidak** dikurangi kredit itu), perubahan barang dalam proses, dan beban kapasitas menganggur.
- Tanda dan saldo: bersaldo **kredit**, jadi ditulis **negatif**, dan kumulatif sejak Januari. Nilainya mengikuti produksi bulan itu, bukan penjualan. Selisihnya dengan biaya konversi yang sudah sampai ke beban pokok adalah perubahan biaya konversi di persediaan.
- Pemeriksaan: isi per bulan juga sama dengan biaya SDM LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK + penyusutan bertujuan PABRIK + overhead tunai kedua engine (K-66) − beban kapasitas menganggur kedua engine.

Tiga akun masuk daftar akun dengan nilai nol di ketiga bulan: `KAPITALISASI_BIAYA` (pengurang beban untuk biaya SDM pabrik yang dikapitalisasi; porsinya kosong, K-117), serta `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN` (uang muka dan beban hak ambil-atau-bayar bahan E3; isiannya kosong, K-17).

Hubungan kontrol TB setiap bulan: jumlah semua akun neraca (aset, liabilitas, ekuitas; saldo laba sudah memuat laba sampai bulan itu) = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` satu-satunya akun yang masih mencatat ulang biaya tanpa akun lawan: overhead tetap yang tidak terserap sudah tercatat menurut sifat. Penjualan internal yang tidak dieliminasi tidak mengganggu hubungan ini, karena penjualan dan beban pokok di TB lebih besar dengan jumlah yang sama.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E2 | pendapatan kotor semua produk dan kanal kedua engine (K-10, K-110), **termasuk** kanal transfer E3 pada harga daftar 62.000 |
| POTONGAN | E3 + E2 | K-11, K-111, termasuk potongan 20% kanal transfer |
| KLAIM, RETUR | E3 + E2 | K-12, K-13, K-112, K-113 |
| PDPT_SAMPINGAN | E3 + E2 | penjualan ikutan ubin (K-15) + penjualan KW sanitasi (K-115) |
| JUAL_KHUSUS | E3 | beban olah dan jual ikutan (K-15) |
| HPP | E3 + E2 | beban pokok per produk (K-35, K-135), sebelum eliminasi |
| HPP_IKUTAN | E3 | beban pokok ikutan (K-23b) |
| IDLE | E3 + E2 | beban kapasitas menganggur E3 (K-31, hanya Januari) + E2 (K-131, nol) |
| AFKIR, VARIANS | E3 + E2 | nol di masukan ini |
| BIAYA_DISERAP | E3 + E2 | pengurang beban, **negatif**: upah langsung + energi proses + overhead per produk kedua engine (K-33, K-28, K-32, K-133, K-128, K-132) |
| KAPITALISASI_BIAYA | E2 | nol (K-117) |
| ENERGI | E3 + E2 | energi proses (K-28, K-128), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 + E2 | pool 4, 5, 6 kedua engine: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 + E2 | pool 7 sampai 10 kedua engine |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari kedua engine | upah harian dan borongan E3 + biaya shift E3 + upah harian dan borongan E2 + biaya shift E2 (K-52) |
| IMBALAN, PROMOSI, LISTING, KIRIM, KOMISI, CKPN_BEBAN, AMORT_PREPAID | lapis umum | K-57, K-42, K-43, K-40, K-41, K-90, K-65 |
| GA_SEWA_KANTOR, GA_PROFESIONAL, GA_ATK | lapis umum | tiga pos beban umum tunai yang diisi (K-45); 11 akun GA lain nol |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN | lapis umum | K-63 (Maret, rugi), K-100 (Februari) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 (tangguhan nol) |
| JASA_MANAJEMEN, PROVISI_BEBAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol di masukan ini |
| akun blok tidak hidup (K18_*, K20_*, K3_*, BEBAN_NRV) | E3, E2 | nol (K-17, K-117) |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di kedua engine:**
- Kapasitas input per bulan, dengan dan tanpa shift tambahan; jam orang tersedia, dengan dan tanpa shift tambahan; kebutuhan operator per tahap atau stasiun = operator per lini × lini × (shift dasar + shift tambahan dibuka); tahap atau stasiun penentu.
- M² atau unit keluar tahap; susut tak terpakai per tahap dan ikutan per tahap (E3).
- Harga neto per unit, laba kotor per unit, dan margin per produk; bagian variabel beban pokok, upah variabel per produk E3, dan overhead variabel per produk. Bagian variabel beban pokok membagi dengan volume produksi (tidak dijaga).
- Selisih tarif borongan per produk (nol).
- Cek: kapasitas input, kapasitas jam mesin, jam orang, rendemen, neraca massa per tahap dan sepanjang rantai (E3), kredit ikutan, mutasi bahan, barang jadi, ikutan, pita, cukai, cadangan, garansi, alokasi habis, dan upah utuh (E2). Cek neraca massa hanya bermakna di bulan aktual. Cek kapasitas input tidak nol di tahap yang membuka shift tambahan (press Februari, sortir sanitasi Februari dan Maret); ini tidak memengaruhi laporan.

**Memo di lapis khusus:**
- Per produk dan engine: harga jual bersih, biaya per unit jadi, margin per unit, biaya bahan per unit jadi, rendemen kumulatif (volume produksi ÷ input produksi), energi, upah, dan overhead per unit jadi, volume jual, utilisasi penentu. Rasio dibagi volume produksi atau input produksi dan bernilai nol bila pembaginya nol.
- Overhead tetap terserap per unit (jumlah bagian tetap terserap semua pool ÷ jumlah volume produksi; nol bila volume nol) dan biaya tunai per unit terjual ((beban pokok produk − pool penyusutan engine) ÷ volume jual; nol bila volume jual nol).
- Faktor muat kiln ubin dan kiln sanitasi (= utilisasi tahap kiln dan stasiun pembakaran).
- Cek mutasi barang jadi, cek pemindahan biaya ke barang jadi, dan cek alokasi overhead per engine.
- Peta FSLI lapis khusus (pendapatan, bahan, upah langsung, overhead dan energi, beban kapasitas menganggur, persediaan, penjualan ikutan dan KW, cetakan, persediaan ikutan). Peta ini hanya penjumlah ulang, bukan pos laporan, dan baris yang menjumlah dua engine tidak menjanjikan angka gabungan.

Input lapis khusus yang hanya dipakai memo: L3.PRD15.KETUKAN_JAM, L3.PRD15.KEPING_KETUKAN, L3.PRD15.M2_KEPING, L3.PRD15.KAP_KILN, L3.PRD15.TUANG_CETAKAN_HARI, L3.PRD15.CETAKAN_AKTIF, L3.PRD15.KAP_KILN_E2 (K-20, K-120).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E3: susut terukur per tahap, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya.
- E2: pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya, pemakaian provisi garansi menurut buku besar.
- Lapis khusus: stok fisik bahan kedua engine; m² masuk, baik, reject, dan susut ubin aktual; unit dituang, baik, reject, dan susut sanitasi aktual; gas menurut tagihan; kelompok akun GL overhead per engine; volume terjual menurut faktur (kedua engine).

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E3.SUSUT_UKUR, L2.E3.PAKAI_GL, L2.E2.PAKAI_GL, L2.E2.GARANSI_PAKAI_GL, L3.PRD15.STOK_FISIK_E3, L3.PRD15.STOK_FISIK_E2, L3.PRD15.M2_MASUK_AKT, L3.PRD15.M2_BAIK_AKT, L3.PRD15.M2_REJECT_AKT, L3.PRD15.M2_SUSUT_AKT, L3.PRD15.UNIT_MASUK_AKT, L3.PRD15.UNIT_BAIK_AKT, L3.PRD15.UNIT_REJECT_AKT, L3.PRD15.UNIT_SUSUT_AKT, L3.PRD15.GAS_TAGIHAN_AKT, L3.PRD15.KELOMPOK_GL, L3.PRD15.VOL_JUAL_AKT_E3, L3.PRD15.VOL_JUAL_AKT_E2.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E2` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus. Anggota `paket kloset dan ubin proyek`, `ubin lantai paket proyek`, dan kanal `transfer ke lini sanitasi` tidak ada di catatan registry; mereka ditambahkan masukan.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 dan E3 | `toko bangunan dan distributor`, `proyek dan pengembang`, `transfer ke lini sanitasi` (urutan ini) | K-140, K-142 |
| kanal `c` | E2 | `toko bangunan dan distributor`, `proyek dan pengembang` (nama sama dengan L1) | K-140 |
| produk `p` | E3 | `ubin keramik`, `ubin granit porselen` | K-10 |
| tahap `s` | E3 | `giling dan spray dryer`, `press`, `glasir dan dekorasi`, `kiln`, `sortir` (**berurutan** hulu ke hilir); atribut basis upah `BULANAN`, `BULANAN`, `JAM`, `BULANAN`, `BORONG` | K-20, K-21, K-33 |
| bahan `m` | E3 | `tanah liat`, `feldspar`, `pasir silika dan frit` (atribut kelompok `BODY`), `glasir`, `tinta digital` (`GLASIR`), `kemasan dan karton ubin` (`KEMASAN`) | K-24 sampai K-27 |
| energi `j` | E3 | `gas`, `listrik` | K-28 |
| ikutan `b` | E3 | `ubin grade kedua`, `afal dan pecahan` | K-15, K-23a, K-23b |
| pool `g` | E3 | `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan laboratorium`, `asuransi pabrik` | sepuluh pool K-29, **berurutan** |
| produk `p` | E2 | `kloset`, `wastafel dan perlengkapan`, `paket kloset dan ubin proyek` | K-110 |
| stasiun `s` | E2 | `slip casting`, `pengeringan dan rapikan`, `glasir sanitasi`, `pembakaran sanitasi`, `sortir sanitasi` (**berurutan**); atribut basis upah `BORONG`, `JAM`, `BULANAN`, `BULANAN`, `BULANAN` | K-120, K-121a, K-133 |
| bahan `m` | E2 | `slip tanah liat dan kaolin`, `feldspar dan silika sanitasi` (atribut kelompok `SLIP`), `glasir sanitasi` (`GLASIR`), `cetakan gips` (`CETAKAN`), `kemasan sanitasi` (`KEMASAN`), `ubin lantai paket proyek` (tanpa atribut) | K-124 sampai K-127 |
| energi `j` | E2 | `gas`, `listrik` | K-128 |
| pool `g` | E2 | sepuluh nama yang sama dengan pool E3, urutan sama | K-129, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `lini press dan kiln`, `kiln sanitasi baru` (atribut `L1.11.TUJUAN=PABRIK`), `truk pengiriman` (`JUAL`), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang barang jadi sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.STASIUN, L2.E3.PRODUK, L2.E3.KANAL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.IKUTAN, L2.E3.POOL, L2.E3.KEMASAN, L2.E2.STASIUN, L2.E2.PRODUK, L2.E2.KANAL, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL (diisi lewat `anggota.csv` lingkup engine); L3.PRD15.PRODUK_E3, L3.PRD15.STASIUN_E3, L3.PRD15.BAHAN_E3, L3.PRD15.KANAL_E3, L3.PRD15.ENERGI_E3, L3.PRD15.IKUTAN_E3, L3.PRD15.PRODUK_E2, L3.PRD15.STASIUN_E2, L3.PRD15.BAHAN_E2, L3.PRD15.KANAL_E2, L3.PRD15.ENERGI_E2 (catatannya diganti `anggota.csv`). Dimensi kemasan beredar `q` E3 tidak punya anggota (K-17).
Input (daftar anggota lapis umum): L1.1.PERIODE (dari `periode.csv`), L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS (lewat `anggota.csv` lingkup L1). L1.16.MAP_GL dan L1.18.ENTITAS tidak punya anggota: pemetaan GL hanya untuk bulan aktual, dan tidak ada alokasi antarentitas (K-45).

Hal yang berlaku untuk tabel di atas:
- Basis upah ditulis dua kali dengan nilai sama: sebagai atribut anggota `s` dan sebagai isian L2.E3.BASIS_UPAH dan L2.E2.BASIS_UPAH. Nilai teks ditulis persis `JAM`, `BORONG`, atau `BULANAN`.
- Kelompok bahan ditulis dua kali dengan nilai sama: sebagai atribut anggota `m` dan sebagai isian L3.PRD15.KELOMPOK_BAHAN_E3 dan L3.PRD15.KELOMPOK_BAHAN_E2. Hanya `BODY` (E3) dan `SLIP` (E2) yang dipakai hitungan (K-24, K-124); nilai lain hanya label.
- Basis pakai L2.E2.BASIS_PAKAI diisi teks persis `BAGUS` untuk ubin lantai paket proyek (K-124). Bahan tanpa basis mengikuti input.
- Dimensi `g` dipakai dua engine dengan nama yang sama; porsi variabel, dasar, dan tarif pool diisi per engine, di baris engine masing-masing.
- Bahan, energi, dan tahap kedua engine adalah daftar terpisah walaupun ada nama yang sama (`gas`, `listrik`, `glasir sanitasi` sebagai bahan dan sebagai stasiun). Harga energi diisi per engine.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini tidak ada pembagi dijaga yang bernilai nol pada pos laporan atau pos rinci. Jaga ini berlaku antara lain untuk:
- harga rata-rata bahan, biaya rata-rata per unit barang jadi, dan nilai rata-rata ikutan (K-27, K-35, K-23b, K-127, K-135);
- harga bahan E3 bila (1 − susut terima) nol (K-25) dan harga landed E2 bila (1 − susut terima) nol (K-125);
- cetakan per unit dituang bila umur cetakan kosong (K-124) dan kapasitas tuang per jam bila lini × shift × jam slip casting nol (memo);
- utilisasi tahap atau stasiun bila jam tersedia nol; shift tambahan bila jam per shift nol (K-22a, K-122a);
- alokasi pool dan bagian mengikuti kegiatan bila jumlah basis nol (K-29a, K-32, K-129a, K-132);
- pembagian biaya shift E2 ke produk bila jam mesin stasiun nol (K-133 butir 2);
- rasio memo lapis khusus dan harga neto per unit;
- nilai rata-rata pita, pungutan melekat, dan cadangan (blok kosong, K-17, K-117).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E3: hasil kali rendemen tahap hilir (K-21); utilisasi kapasitas normal E3 (K-31); jumlah jam orang kedua produk ubin (K-33); jumlah biaya produksi (pembagi varians per produk, K-36); volume produksi tiap produk (memo bagian variabel beban pokok).
- E2: hasil kali (1 − reject) stasiun hilir (K-121a); utilisasi kapasitas normal E2 (K-131); jumlah jam orang semua produk E2 (K-133 butir 3); jumlah biaya produksi (K-136); volume produksi tiap produk (memo).
- Lapis umum: hari kalender (dari `periode.csv`); umur aset dan masa sewa (K-62, K-64).
