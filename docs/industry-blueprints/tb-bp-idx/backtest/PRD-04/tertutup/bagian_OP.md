## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` di `POS-RINCI.csv` berarti liter.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD04.HARGA_SUSU_LITER | Harga susu segar per liter dibayar (K-25 butir 2) = harga per kg padatan × kg padatan per liter − potongan mutu; **sebelum** dibagi (1 − susut timbang terima) dan sebelum skenario bahan, jadi tidak sama dengan harga bahan susu segar. |
| L3.PRD04.REND_STD | Rendemen tahap penerimaan dan standardisasi per produk susu (K-21) = 1 − porsi krim − susut standardisasi; **tidak** memasukkan krim sebagai keluaran bagus. |
| L2.E3.PDPT_NETO | Pendapatan neto E3 per produk dan kanal (K-14): kotor − potongan − klaim − retur, termasuk bagian internal kanal horeka dan institusi; **tidak** dikurangi eliminasi dan tidak termasuk penjualan krim. |
| L2.E3.VOL_PROD | Volume produksi susu jadi per produk dalam liter (K-23) = jual + target stok + liter dihapus − stok awal, minimal nol; **tidak** termasuk krim dan liter yang hilang di rendemen. |
| L2.E3.INPUT_UNIT | Input produksi per produk susu (K-21): liter masuk tahap penerimaan dan standardisasi; **termasuk** liter yang kemudian menjadi krim dan susut, dan **tidak** dikalikan selisih pemakaian bahan. |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara empat tahap E3 (K-22), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E3.BIAYA_SHIFT | Biaya shift tambahan per tahap E3 (K-22a) = shift dibuka × biaya per shift × indeks upah; **tidak** termasuk upah harian dan borongan E3. |
| L2.E3.UPAH_VARIABEL | Upah harian dan borongan E3 (K-33 butir 1): jam orang tahap JAM × tarif jam + liter keluar tahap BORONG × tarif borongan, × indeks upah; **tidak** termasuk biaya shift tambahan (K-22a) dan tidak termasuk upah harian E2. |
| L2.E3.BELI_RP | Nilai pembelian bahan E3 per bahan (K-26) = satuan dibeli × harga bahan, tanpa PPN; **tidak** dikurangi penjualan internal (pengurangan itu baru di lapis umum, K-142). |
| L2.E3.SALDO_BAHAN | Saldo persediaan bahan E3 akhir bulan per bahan, dalam rupiah (K-27); **tidak** termasuk persediaan krim, barang dalam proses, dan barang jadi. |
| L2.E3.ENERGI | Biaya energi proses per produk susu (K-28), dari liter **masuk** tahap, diindeks inflasi; **tidak** termasuk pool listrik pabrik (pool 4) dan bagian mengikuti kegiatannya. |
| L2.E3.KREDIT_IKUTAN | Kredit krim per produk susu (K-23a) = liter krim terbentuk dari produk itu × nilai realisasi neto (harga krim × (1 − 8%)); **tidak** memakai harga jual penuh dan **tidak** sama dengan pendapatan krim. |
| L2.E3.PDPT_IKUTAN | Penjualan krim (K-15) = liter krim terjual × harga jual krim penuh; **tidak** dikurangi beban olah dan jual 8% (beban itu di beban penjualan). |
| L2.E3.HPP_IKUTAN | Beban pokok krim terjual (K-23b) = liter krim terjual × nilai rata-rata tertimbang persediaan krim; **tidak** sama dengan kredit krim bulan itu. |
| L2.E3.IDLE | Beban kapasitas menganggur E3 (K-31, K-32): bagian tetap pool E3 yang tidak terserap ditambah pool tanpa basis; **tidak** termasuk beban kapasitas menganggur E2. |
| L2.E3.OVH_PRODUK | Overhead per produk susu (K-32): alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-29a); **tidak** termasuk beban kapasitas menganggur, energi proses, dan upah langsung. |
| L2.E3.UPAH_PRODUK | Upah langsung per produk susu (K-33 butir 2) = biaya SDM LANGSUNG seluruhnya × 0,55 menurut jam orang, **termasuk** 55% upah harian dan biaya shift kedua engine; **tidak** termasuk bagian 45% yang dipikul E2. |
| L2.E3.BIAYA_PROD | Biaya produksi per produk susu (K-34) = bahan + upah langsung + energi + overhead − kredit krim; **tidak** termasuk perubahan barang dalam proses dan beban kapasitas menganggur. |
| L2.E3.HPP_UNIT | Biaya rata-rata per liter susu jadi (K-35), dari saldo barang jadi awal + biaya selesai sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan beban pokok krim. |
| L2.E3.HPP | Beban pokok per produk susu (K-35) = volume jual semua kanal × biaya rata-rata per liter, **termasuk** bagian yang dijual internal; **tidak** dikurangi eliminasi dan tidak termasuk afkir. |
| L2.E3.IF_PDPT_INTERNAL | Penjualan internal E3 (K-142) = 0,25 × pendapatan neto E3 kanal horeka dan institusi (kedua produk); **tidak** termasuk penjualan krim. |
| L2.E3.IF_HPP | Beban pokok E3 yang dikirim ke lapis umum (K-37) = beban pokok produk + beban kapasitas menganggur E3 + afkir + beban pokok krim; **sebelum** eliminasi penjualan internal. |
| L3.PRD04.HARGA_LANDED_E2 | Harga landed per satuan bahan E2 (K-125 butir 1) = (harga pesanan + ongkos − potongan × porsi lot dipotong) ÷ (1 − susut terima); **tidak** dikali skenario bahan dan tidak diindeks. |
| L2.E2.PDPT_NETO | Pendapatan neto E2 per produk dan kanal (K-114): kotor − potongan − klaim − retur; **tidak** dikurangi penjualan internal (E2 tidak punya). |
| L2.E2.VOL_PROD | Volume produksi minuman jadi per produk dalam liter (K-123); **tidak** termasuk liter reject di stasiun. |
| L2.E2.INPUT_STASIUN | Liter masuk per produk dan stasiun E2 (K-121a), nol untuk air minum dalam kemasan di pencampuran sirup; **tidak** sama dengan liter keluar stasiun. |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara tiga stasiun E2 (K-122), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun E2 (K-122a) = shift dibuka × biaya per shift × indeks upah; **tidak** termasuk upah harian dan borongan E2. |
| L2.E2.SHIFT_PRODUK | Biaya shift E2 yang dibebankan ke produk (K-133 butir 2), menurut porsi jam mesin produk di stasiun yang membuka shift; **tidak** dibagi menurut jam orang dan tidak termasuk biaya shift E3. |
| L2.E2.UPAH_VARIABEL | Upah harian dan borongan E2 (K-133 butir 1, jumlah atas produk): jam orang stasiun JAM × tarif jam + liter keluar stasiun BORONG × 45, × indeks upah; **tidak** termasuk biaya shift tambahan dan tidak termasuk upah harian E3. |
| L2.E2.UPAH_VAR_PRODUK | Upah harian dan borongan E2 per produk (K-133 butir 1); **tidak** termasuk biaya shift (butir 2) dan sisa biaya SDM LANGSUNG (butir 3). |
| L2.E2.UPAH_PRODUK | Upah langsung per produk minuman (K-133) = butir 1 + butir 2 + butir 3; jumlahnya = biaya SDM LANGSUNG × 0,45, **termasuk** 45% upah harian dan biaya shift E3 lewat butir 3. |
| L2.E2.PAKAI_M | Pemakaian per bahan E2 dalam satuan bahan (K-124) = jumlah atas produk dari input produksi × resep × (1 − setel ulang) × (1 + selisih); **tidak** termasuk target stok. |
| L2.E2.BELI_RP | Nilai pembelian bahan E2 per bahan (K-126) = satuan dibeli × harga landed × (1 + skenario bahan), tanpa PPN; **tidak** memuat pembelian susu dari lini susu. |
| L2.E2.ENERGI | Biaya energi proses per produk minuman (K-128), dari liter **keluar** stasiun, diindeks inflasi; **tidak** termasuk pool listrik pabrik E2. |
| L2.E2.OVH_PRODUK | Overhead per produk minuman (K-132): alokasi sepuluh pool E2 + bagian mengikuti kegiatan E2; **tidak** termasuk energi proses dan upah langsung. |
| L2.E2.BIAYA_PROD | Biaya produksi per produk minuman (K-134) = bahan + upah langsung + energi + overhead; **tidak** termasuk perubahan barang dalam proses. |
| L2.E2.HPP_UNIT | Biaya rata-rata per liter minuman jadi (K-135), sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur. |
| L2.E2.HPP | Beban pokok per produk minuman (K-135) = volume jual × biaya rata-rata per liter; **tidak** termasuk afkir. |
| L2.E2.AFKIR | Penghapusan barang jadi minuman per produk (K-135) = liter dihapus (stok awal × persen kedaluwarsa) × biaya rata-rata per liter bulan itu; **tidak** termasuk reject di stasiun. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi; horizon dalam satu tahun). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif. Pendapatan bersaldo kredit, kecuali akun potongan, klaim, dan retur yang bersaldo debit.

TB **tidak** memuat eliminasi penjualan internal: akun penjualan dan beban pokok dicatat sebelum eliminasi (K-142), dan tidak ada akun eliminasi yang terisi.

Gaji, upah, penyusutan, overhead, dan energi dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke produk masuk persediaan, lalu menjadi beban pokok per produk. Akun `BIAYA_DISERAP` adalah pengurang beban yang mencegah biaya itu tercatat dua kali:
- Isi per bulan = jumlah atas semua produk **kedua engine** dari biaya konversi: upah langsung per produk (K-33 butir 2, K-133) + energi proses per produk (K-28, K-128) + overhead per produk (K-32, K-132, termasuk bagian mengikuti kegiatan K-29a, K-129a).
- Tidak termasuk: biaya bahan, kredit krim (biaya konversi E3 **tidak** dikurangi kredit itu), perubahan barang dalam proses, dan beban kapasitas menganggur.
- Tanda dan saldo: bersaldo **kredit**, jadi ditulis **negatif**, dan kumulatif sejak Januari. Nilainya mengikuti produksi bulan itu, bukan penjualan. Selisihnya dengan biaya konversi yang sudah sampai ke beban pokok adalah perubahan biaya konversi di persediaan.
- Pemeriksaan: isi per bulan juga sama dengan biaya SDM LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK + penyusutan bertujuan PABRIK + overhead tunai kedua engine (K-66) − beban kapasitas menganggur kedua engine.

Tiga akun masuk daftar akun dengan nilai nol di ketiga bulan: `KAPITALISASI_BIAYA` (pengurang beban untuk biaya SDM pabrik yang dikapitalisasi; porsinya kosong, K-117), serta `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN` (uang muka dan beban hak ambil-atau-bayar bahan E3; isiannya kosong, K-17).

Hubungan kontrol TB setiap bulan: jumlah semua akun neraca (aset, liabilitas, ekuitas; saldo laba sudah memuat laba sampai bulan itu) = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` satu-satunya akun yang masih mencatat ulang biaya tanpa akun lawan: overhead tetap yang tidak terserap sudah tercatat menurut sifat. Penjualan internal yang tidak dieliminasi tidak mengganggu hubungan ini, karena penjualan dan beban pokok di TB lebih besar dengan jumlah yang sama.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E2 | pendapatan kotor semua produk dan kanal kedua engine (K-10, K-110), **termasuk** bagian internal E3 |
| POTONGAN, KLAIM, RETUR | E3 + E2 | K-11 sampai K-13, K-111 sampai K-113 |
| PDPT_SAMPINGAN | E3 | penjualan krim (K-15) |
| JUAL_KHUSUS | E3 | beban olah dan jual krim (K-15) |
| HPP | E3 + E2 | beban pokok per produk (K-35, K-135), sebelum eliminasi |
| HPP_IKUTAN | E3 | beban pokok krim (K-23b) |
| IDLE | E3 + E2 | beban kapasitas menganggur E3 (K-31) + E2 (K-131, nol) |
| AFKIR | E3 + E2 | afkir barang jadi (K-35, K-135) |
| VARIANS | E3 + E2 | nol pada bulan BP |
| BIAYA_DISERAP | E3 + E2 | pengurang beban, **negatif**: upah langsung + energi proses + overhead per produk kedua engine (K-33, K-28, K-32, K-133, K-128, K-132) |
| KAPITALISASI_BIAYA | E2 | nol (K-117) |
| ENERGI | E3 + E2 | energi proses (K-28, K-128), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 + E2 | pool 4, 5, 6 kedua engine: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 + E2 | pool 7 sampai 10 kedua engine |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari kedua engine | upah harian E3 + biaya shift E3 + upah harian E2 + biaya shift E2 (K-52) |
| IMBALAN, PROMOSI, LISTING, KIRIM, KOMISI, CKPN_BEBAN, AMORT_PREPAID | lapis umum | K-57, K-42, K-43, K-40, K-41, K-90, K-65 |
| GA_SEWA_KANTOR, GA_PROFESIONAL, GA_ATK | lapis umum | tiga pos beban umum tunai yang diisi (K-45); 11 akun GA lain nol |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN | lapis umum | K-63 (Maret), K-100 (Februari) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 (tangguhan nol) |
| JASA_MANAJEMEN, PROVISI_BEBAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol di masukan ini |
| akun blok tidak hidup (K18_*, K20_*, K3_*, BEBAN_NRV) | E3, E2 | nol (K-17, K-117) |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di kedua engine:**
- Kapasitas input per bulan, dengan dan tanpa shift tambahan; jam orang tersedia, dengan dan tanpa shift tambahan; kebutuhan operator per tahap atau stasiun = operator per lini × lini × (shift dasar + shift tambahan dibuka); tahap atau stasiun penentu.
- Liter keluar tahap; susut tak terpakai per tahap dan krim per tahap (E3).
- Harga neto per liter, laba kotor per liter, dan margin per produk; bagian variabel beban pokok, upah variabel per produk E3, dan overhead variabel per produk. Bagian variabel beban pokok membagi dengan volume produksi (tidak dijaga).
- Selisih tarif borongan per produk (nol).
- Cek: kapasitas input, kapasitas jam mesin, jam orang, rendemen, neraca massa per tahap dan sepanjang rantai (E3), kredit krim, mutasi bahan, barang jadi, krim, pita, cukai, cadangan, garansi, alokasi habis, dan upah utuh (E2). Cek neraca massa hanya bermakna di bulan aktual.

**Memo di lapis khusus:**
- Per produk dan engine: harga jual bersih, biaya per liter jadi, margin per liter, biaya bahan per liter, rendemen kumulatif (volume produksi ÷ input produksi), energi, upah, overhead, kredit krim (E3), dan kemasan per liter jadi. Rasio dibagi volume produksi atau input produksi dan bernilai nol bila pembaginya nol.
- Cek mutasi barang jadi, cek pemindahan biaya ke barang jadi, dan cek alokasi overhead per engine.
- Cek hari stok susu jadi tidak melebihi umur simpan (pasteurisasi 14 hari, UHT 270 hari; nol di masukan ini).
- Cek keseimbangan padatan: kg padatan susu masuk − padatan produk jadi − padatan krim − padatan susut. Padatan produk, krim, dan susut rekaan tidak disetel menutup neraca, jadi cek ini tidak nol; ia tidak memengaruhi laporan.
- Peta FSLI lapis khusus (pendapatan, persediaan bahan, barang dalam proses, barang jadi, beban pokok bahan, upah langsung, overhead dan energi, afkir, beban kapasitas menganggur, saldo krim). Peta ini hanya penjumlah ulang, bukan pos laporan.

Input lapis khusus yang hanya dipakai memo: L3.PRD04.UMUR_SIMPAN_E3, L3.PRD04.PADATAN_PRODUK, L3.PRD04.PADATAN_KRIM, L3.PRD04.PADATAN_SUSUT, L3.PRD04.ISI_UNIT_E3.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E3: susut terukur per tahap, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya.
- E2: pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya, pemakaian provisi garansi menurut buku besar.
- Lapis khusus: liter diproses, flush, reject, dan unit bagus filler aktual; volume terjual menurut faktur (kedua engine); stok fisik bahan minuman.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E3.SUSUT_UKUR, L2.E3.PAKAI_GL, L2.E2.PAKAI_GL, L2.E2.GARANSI_PAKAI_GL, L3.PRD04.LITER_PROSES_AKT, L3.PRD04.FLUSH_AKT, L3.PRD04.REJECT_ISI_AKT, L3.PRD04.UNIT_BAGUS_AKT, L3.PRD04.VOL_JUAL_AKT_E3, L3.PRD04.VOL_JUAL_AKT_E2, L3.PRD04.STOK_FISIK_E2.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E2` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E3, dan E2 | `ritel modern`, `distributor dan pasar tradisional`, `horeka dan institusi`, `daring` (urutan ini, nama sama di ketiga lingkup) | K-140 |
| produk `p` | E3 | `susu pasteurisasi dan yoghurt`, `susu UHT dan kental` | K-10 |
| tahap `s` | E3 | `penerimaan dan standardisasi`, `perlakuan panas`, `pengisian`, `pengemasan` (**berurutan** hulu ke hilir); atribut basis upah `BULANAN`, `BULANAN`, `JAM`, `BORONG` | K-20, K-21, K-33 |
| bahan `m` | E3 | `susu segar`, `kultur dan bahan penstabil`, `gula dan perisa susu`, `kemasan primer susu`, `karton dan palet susu` | K-24 sampai K-27 |
| energi `j` | E3 | `uap`, `listrik`, `pendingin` | K-28 |
| ikutan `b` | E3 | `krim terpisah` | K-15, K-23a, K-23b |
| pool `g` | E3 | `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik` | sepuluh pool K-29, **berurutan** |
| produk `p` | E2 | `teh dan minuman siap minum`, `sari buah`, `air minum dalam kemasan` | K-110 |
| stasiun `s` | E2 | `pencampuran sirup`, `pengisian minuman`, `pengemasan minuman` (**berurutan**); atribut basis upah `BULANAN`, `JAM`, `BORONG` | K-120, K-121, K-133 |
| bahan `m` | E2 | `gula dan pemanis`, `konsentrat dan perisa`, `air proses dan bahan curah`, `kemasan primer minuman`, `karton minuman` | K-124 sampai K-127 |
| energi `j` | E2 | `listrik`, `uap` | K-128 |
| pool `g` | E2 | sepuluh nama yang sama dengan pool E3, urutan sama | K-129, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `lini proses dan pengisian`, `mesin pengisi aseptik baru` (atribut `L1.11.TUJUAN=PABRIK`), `kendaraan berpendingin` (`JUAL`), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang dingin sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.STASIUN, L2.E3.PRODUK, L2.E3.KANAL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.IKUTAN, L2.E3.POOL, L2.E3.KEMASAN, L2.E2.STASIUN, L2.E2.PRODUK, L2.E2.KANAL, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL (diisi lewat `anggota.csv` lingkup engine); L3.PRD04.PRODUK_E3, L3.PRD04.STASIUN_E3, L3.PRD04.BAHAN_E3, L3.PRD04.KANAL_E3, L3.PRD04.ENERGI_E3, L3.PRD04.IKUTAN_E3, L3.PRD04.PRODUK_E2, L3.PRD04.STASIUN_E2, L3.PRD04.BAHAN_E2, L3.PRD04.KANAL_E2, L3.PRD04.ENERGI_E2 (catatannya diganti `anggota.csv`). Dimensi kemasan beredar `q` E3 tidak punya anggota (K-17).
Input (daftar anggota lapis umum): L1.1.PERIODE (dari `periode.csv`), L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS (lewat `anggota.csv` lingkup L1). L1.16.MAP_GL dan L1.18.ENTITAS tidak punya anggota: pemetaan GL hanya untuk bulan aktual, dan tidak ada alokasi antarentitas (K-45).

Hal yang berlaku untuk tabel di atas:
- Basis upah ditulis dua kali dengan nilai sama: sebagai atribut anggota `s` dan sebagai isian L2.E3.BASIS_UPAH dan L2.E2.BASIS_UPAH. Nilai teks ditulis persis `JAM`, `BORONG`, atau `BULANAN`.
- Penanda rute L2.E2.TIDAK_LEWAT diisi teks persis `YA` (K-121). Sel tanpa penanda berarti stasiun dilewati. E3 tidak memakai penanda rute.
- Dimensi `g` dipakai dua engine dengan nama yang sama; porsi variabel, dasar, dan tarif pool diisi per engine, di baris engine masing-masing.
- Bahan, energi, dan tahap kedua engine adalah daftar terpisah walaupun ada nama yang sama (`listrik`, `uap`). Harga energi diisi per engine.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini tidak ada pembagi dijaga yang bernilai nol pada pos laporan atau pos rinci. Jaga ini berlaku antara lain untuk:
- harga rata-rata bahan, biaya rata-rata per liter barang jadi, dan nilai rata-rata krim (K-27, K-35, K-23b, K-127, K-135);
- harga susu bila (1 − susut timbang) nol (K-25) dan harga landed bila (1 − susut terima) nol (K-125);
- utilisasi tahap atau stasiun bila jam tersedia nol; shift tambahan bila jam per shift nol (K-22a, K-122a);
- alokasi pool dan bagian mengikuti kegiatan bila jumlah basis nol (K-29a, K-32, K-129a, K-132);
- pembagian biaya shift E2 ke produk bila jam mesin stasiun nol (K-133 butir 2). Di pencampuran sirup air minum dalam kemasan berjam mesin nol, tetapi jam mesin stasiun itu tidak nol;
- rasio memo lapis khusus dan harga neto per liter;
- nilai rata-rata pita, pungutan melekat, dan cadangan (blok kosong, K-17, K-117).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E3: hasil kali rendemen tahap hilir (K-21); utilisasi kapasitas normal E3 (K-31); jumlah jam orang kedua produk susu (K-33); jumlah biaya produksi (pembagi varians per produk, K-36); volume produksi tiap produk (memo bagian variabel beban pokok).
- E2: hasil kali (1 − reject) stasiun hilir yang dilewati (K-121a); utilisasi kapasitas normal E2 (K-131); jumlah jam orang semua produk E2 (K-133 butir 3); jumlah biaya produksi (K-136); volume produksi tiap produk (memo).
- Lapis umum: hari kalender (dari `periode.csv`); umur aset dan masa sewa (K-62, K-64).
