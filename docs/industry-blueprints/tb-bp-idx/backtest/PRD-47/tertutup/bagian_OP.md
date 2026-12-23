## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif, kecuali yang namanya kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` berarti m3 untuk beton siap pakai dan unit elemen untuk precast.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD47.VOL_DITERIMA | Volume beton siap pakai diterima pelanggan per produk di kanal ready mix (K-10) = m3 diminta × (1 − porsi tertolak); **sebelum** skenario volume dan **tidak** dikurangi reject batching (beton kembali dan ditolak di lokasi adalah reject produksi, K-21a). Pasangan lain nol. |
| L3.PRD47.PASOK_STRUKTUR | Unit precast struktur dipasok ke kontrak (K-10, K-141) = pemakaian elemen struktur kontrak ÷ (1 + skenario volume); **termasuk** elemen untuk VO dan untuk bagian yang dipasang subkon; **tidak** termasuk penjualan putus. |
| L2.E2.INPUT_STASIUN | Unit masuk per produk dan stasiun plant (K-21a) = volume produksi ÷ faktor hilir stasiun itu; nol untuk beton siap pakai di pencetakan dan curing; **tidak** sama dengan unit keluar stasiun. |
| L2.E2.VOL_PROD | Volume produksi unit bagus per produk (K-23) = jual semua kanal (termasuk pasokan) + target stok + unit dihapus − stok awal, minimal nol; **tidak** termasuk unit reject di stasiun. |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara tiga stasiun plant (K-22), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E2.FAKTOR_SERAP | Faktor serap plant (K-31) = min(1; utilisasi penentu plant ÷ 0,75); **tidak** sama dengan faktor serap kontrak. |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan dibuka per stasiun (K-22a), bilangan bulat dibulatkan ke atas, paling banyak sebesar cadangan; stasiun tanpa cadangan nol. |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun (K-22a) = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian dan borongan plant. |
| L2.E2.SHIFT_PRODUK | Biaya shift plant yang dibebankan ke produk (K-33 butir 2), menurut porsi jam mesin produk di stasiun yang membuka shift; **tidak** dibagi menurut jam orang, dan tidak termasuk bagian 30% biaya shift yang dipikul kontrak lewat K-133. |
| L2.E2.PDPT_NETO | Pendapatan neto plant per produk dan kanal (K-14) = kotor − potongan − klaim − retur, **termasuk** kanal pasokan pada harga transfer; **tidak** dikurangi eliminasi internal. |
| L3.PRD47.KIRIM_TOTAL | Biaya kirim plant per kanal (K-18) = volume jual kanal × biaya kirim per unit kanal; kanal pasokan nol; **tidak** termasuk pengiriman lapis umum (K-40, nol) dan tidak diindeks. |
| L2.E2.BELI_RP | Nilai pembelian bahan plant per bahan (K-26) = satuan dibeli × harga beli × (1 + skenario bahan), tanpa PPN; **tidak** dikurangi penjualan internal (pengurangan itu di lapis umum, K-142) dan tidak memuat pembelian elemen kontrak. |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang bahan plant bulan itu (K-27) = (saldo awal Rp + pembelian Rp) ÷ (stok awal + pembelian satuan); **tidak** sama dengan harga beli bulan itu. |
| L2.E2.UPAH_VARIABEL | Upah harian dan borongan plant (K-33 butir 1, jumlah atas produk): jam orang pencetakan × tarif jam + unit keluar batching × 8.000 + unit keluar curing × 25.000, × indeks upah; **tidak** termasuk biaya shift tambahan dan tidak termasuk upah harian kontrak. |
| L2.E2.IF_UPAH_VARIABEL | Upah harian plant yang dikirim ke lapis umum (K-38) = upah harian dan borongan plant + biaya shift plant semua stasiun; **tidak** termasuk upah harian kontrak (K-128) dan bukan bagian plant atas biaya SDM. |
| L2.E2.UPAH_PRODUK | Upah langsung per produk plant (K-33) = butir 1 + butir 2 + butir 3; jumlah atas produk = biaya SDM LANGSUNG × 0,7, **termasuk** 70% upah harian kontrak lewat butir 3. |
| L2.E2.ENERGI | Energi proses per produk plant (K-28), dari unit **keluar** stasiun, diindeks inflasi; **tidak** termasuk pool listrik plant umum dan bagian mengikuti kegiatannya. |
| L2.E2.POOL_LISTRIK_GERAK | Bagian mengikuti kegiatan pool listrik plant umum (K-29a) = 25.000 × jumlah jam mesin semua produk × indeks inflasi; **tidak** termasuk bagian dasar 45 juta. |
| L2.E2.IDLE | Beban kapasitas menganggur plant (K-31) = bagian tetap pool plant yang tidak terserap (ditambah pool tanpa basis); **tidak** termasuk beban kapasitas menganggur kontrak. |
| L2.E2.OVH_PRODUK | Overhead per produk plant (K-32) = alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk energi proses, upah langsung, dan beban kapasitas menganggur. |
| L2.E2.HPP_UNIT | Biaya rata-rata per unit barang jadi plant (K-35) = (saldo barang jadi awal + biaya selesai) ÷ (stok awal + produksi); sama dengan harga transfer elemen (K-141); **tidak** termasuk beban kapasitas menganggur. |
| L2.E2.HPP | Beban pokok per produk plant (K-35) = volume jual **semua kanal termasuk pasokan** × biaya per unit; **tidak** dikurangi eliminasi dan tidak termasuk afkir. |
| L2.E2.SALDO_JADI | Saldo barang jadi plant akhir bulan per produk (K-35) = saldo awal + biaya selesai − beban pokok − afkir; **tidak** termasuk barang dalam proses. |
| L2.E2.IF_PDPT_INTERNAL | Penjualan internal plant (K-142) = pendapatan neto kanal pasokan × porsi internal (1); **tidak** termasuk penjualan putus precast. |
| L2.E7.RAP_TOTAL | RAP per kontrak (K-110) = anggaran biaya langsung ketiga item (elemen dinilai pada biaya per unit plant bulan itu) + anggaran overhead lapangan; **tidak** termasuk VO dan tidak memakai harga beli material. |
| L2.E7.NILAI_KONTRAK_AWAL | Nilai kontrak awal per kontrak (K-111): gedung nilai langsung bulan itu; infrastruktur Januari dan Februari = RAP bulan itu ÷ (1 − markup) × (1 − potongan negosiasi), Maret = nilai Februari (terkunci sejak bulan tanda tangan, **bukan** dihitung ulang dari RAP Maret); **tidak** termasuk VO sah. |
| L2.E7.NILAI_VO_SAH | Nilai VO sah bulan itu per kontrak (K-112) = volume VO × harga kontrak per satuan item bulan itu × porsi sah; **bukan** kumulatif. |
| L2.E7.PROGRES_KUM | Progres fisik kumulatif per kontrak (K-113) = nilai terpasang kumulatif ÷ anggaran biaya langsung termasuk VO; **tidak** sama dengan persentase penyelesaian berbasis biaya. |
| L2.E7.EAC | Estimasi biaya sampai selesai per kontrak (K-114) = biaya kumulatif + sisa biaya langsung × (1 + kenaikan sisa) + sisa overhead lapangan; **tidak** termasuk beban pemeliharaan, kerugian kontrak, material usang, dan beban kapasitas menganggur. |
| L2.E7.POC_KUM | Persentase penyelesaian kumulatif per kontrak (K-114) = min(1; biaya kumulatif ÷ EAC); nol bila EAC nol. |
| L2.E7.PDPT_POC | Pendapatan bulan itu per kontrak (K-115) = nilai kontrak efektif × persentase penyelesaian − pendapatan kumulatif bulan lalu; **bukan** termin. |
| L2.E7.POTONG_UM | Pelunasan uang muka dari termin per kontrak (K-119) = min(saldo uang muka bulan lalu + uang muka diterima; termin bruto × porsi uang muka); **tidak** sama dengan uang muka diterima. |
| L2.E7.TAGIH_PIUTANG | Dasar piutang per kontrak (K-119) = termin bruto − pelunasan uang muka − retensi ditahan + retensi ditagih; **tanpa** PPN dan **bukan** pendapatan. |
| L2.E7.ASET_KONTRAK | Aset kontrak per kontrak (K-119a) = posisi neto (lalu + pendapatan − termin bruto) bila positif; **tidak** termasuk piutang retensi dan saldo uang muka. |
| L2.E7.BELI_RP | Nilai material diterima kontrak per material (K-121) = jumlah diterima × harga beli isian; untuk elemen = pemakaian × harga beli isian; **tidak** termasuk subkon dan sewa alat. |
| L2.E7.UPAH_VARIABEL | Upah harian dan borongan kontrak (K-128) = jam orang item JAM × tarif jam + volume dikerjakan sendiri item BORONG × 60.000, × indeks upah; **tidak** termasuk biaya shift plant dan tidak dikurangi bagian subkon dua kali. |
| L2.E7.UPAH_PROYEK | Upah langsung per kontrak (K-133) = biaya SDM LANGSUNG × 0,3 × porsi jam orang kontrak; **termasuk** 30% upah harian dan biaya shift plant; **tidak** ditelusuri dari upah harian kontrak itu sendiri. |
| L2.E7.IDLE | Beban kapasitas menganggur kontrak (K-131) = bagian tetap pool kontrak yang tidak terserap (ditambah pool tanpa basis, dan ditambah 30% biaya SDM LANGSUNG bila tidak ada jam orang di semua kontrak; keduanya nol di sini); **tidak** termasuk beban kapasitas menganggur plant dan bukan biaya kontrak. |
| L2.E7.BIAYA_KONTRAK | Biaya kontrak bulan itu per kontrak (K-134) = material + upah langsung + subkon dan sewa + overhead lapangan + mobilisasi dan demobilisasi; **tidak** termasuk beban pemeliharaan, kerugian kontrak, material usang, dan beban kapasitas menganggur. |

### O.2 Isi akun TB laba rugi

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat** dan **sebelum** eliminasi: penjualan internal ada di akun penjualan, beban pokok unit pasokan ada di akun beban pokok plant, dan material elemen ada di akun bahan kontrak; tidak ada akun eliminasi yang terisi. Biaya pabrik dan lapangan dicatat penuh di akun SDM, penyusutan, overhead, dan energi. Bagian yang dibebankan ke produk plant masuk persediaan lalu keluar lewat HPP dan AFKIR; bagian itu dikeluarkan lewat kredit di akun BIAYA_DISERAP pada bulan produksinya, jadi tidak terhitung dua kali. Upah dan overhead yang dibebankan ke kontrak hanya ada di akun sifatnya, tanpa akun lawan.

**Hubungan kontrol TB**, tiap akhir bulan: (1) jumlah semua akun neraca = 0; (2) jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE satu-satunya akun reklasifikasi tanpa lawan di paket ini: isinya overhead tetap yang sudah tercatat di akun SDM, penyusutan, dan pool. Tanpa akun IDLE, jumlah akun laba rugi tepat sama dengan − laba bersih kumulatif.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | plant | pendapatan kotor semua produk dan ketiga kanal (K-10, K-10a), **termasuk** kanal pasokan; kredit |
| POTONGAN, KLAIM | plant | K-11, K-12; debit |
| RETUR, PDPT_SAMPINGAN | plant | nol (K-13, K-15) |
| PDPT_KONSTRUKSI | kontrak | pendapatan menurut progres kedua kontrak (K-115); kredit |
| HPP | plant | beban pokok per produk (K-35), termasuk unit pasokan, sebelum eliminasi |
| BIAYA_DISERAP | plant | pengurang beban, **kredit (ditulis negatif)**: − jumlah keempat produk dari upah langsung (K-33, termasuk upah harian, borongan, dan biaya shift plant) + energi proses (K-28) + overhead per produk (K-32, termasuk bagian mengikuti kegiatan), yaitu biaya konversi K-34. **Tanpa** biaya bahan, beban kapasitas menganggur (K-31), biaya kirim, dan semua biaya kontrak. Nilainya menurut **produksi** bulan itu, bukan penjualan, dan sebelum perubahan barang dalam proses. Selisihnya dengan bagian konversi di HPP dan AFKIR adalah bagian konversi dalam perubahan saldo barang dalam proses dan barang jadi |
| AFKIR | plant | afkir barang jadi dihapus (K-35) |
| IDLE | plant + kontrak | beban kapasitas menganggur plant (K-31) + kontrak (K-131); debit; reklasifikasi tanpa akun lawan |
| BEBAN_NRV | kontrak (+ plant nol) | beban penurunan nilai material usang (K-123) |
| VARIANS, VARIANS_KONTRAK | plant, kontrak | nol pada bulan BP |
| ENERGI | plant | energi proses (K-28) |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | plant | pool 4, 5, 6 plant: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | plant | pool 7 sampai 10 plant |
| OVH_LAP_KANTOR_LAP, OVH_LAP_UTIL_LAP, OVH_LAP_PEML_ALAT, OVH_LAP_KESELAMATAN, OVH_LAP_ASURANSI_CAR, OVH_LAP_PENGAMANAN, OVH_LAP_UJI_MUTU | kontrak | pool 4 sampai 10 kontrak; pool 5, 6, 10 termasuk bagian mengikuti kegiatan |
| HPP_BAHAN_KONTRAK | kontrak | biaya material terpasang semua kontrak (K-122), termasuk elemen |
| HPP_SUBKON_KONTRAK, HPP_SEWA_ALAT_KONTRAK | kontrak | K-124, sewa alat K-125 |
| K7_HPP_MOBIL_DEMOB | kontrak | K-126 |
| HPP_PEMELIHARAAN | kontrak | beban pemeliharaan (K-119b) |
| HPP_OVH_TUNDA, HPP_RUGI_KONTRAK | kontrak | nol di masukan ini |
| KAPITALISASI_BIAYA | plant + kontrak | pengurang beban (kredit): biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK, bagian plant (0,7) dan bagian kontrak (0,3), masing-masing × porsi kapitalisasi pengembangan engine itu; nol di masukan ini karena porsi kapitalisasi kedua engine kosong (K-17, K-117) |
| JUAL_KHUSUS | plant + kontrak | biaya kirim plant (K-18) + beban tender dan jaminan (K-118) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari kedua engine | upah harian plant + biaya shift plant + upah harian kontrak (K-52) |
| IMBALAN | lapis umum | K-57 |
| KIRIM | lapis umum | nol (K-40) |
| KOMISI, PROMOSI, LISTING, CKPN_BEBAN | lapis umum | K-41, K-42, K-43, beban kerugian piutang K-90 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI, GA_BANK | lapis umum | beban umum tunai yang diisi (K-45), kedua departemen; lima akun GA lain nol |
| JASA_MANAJEMEN | lapis umum | alokasi biaya bersama entitas lain (K-45) |
| AMORT_PREPAID | lapis umum | K-65 |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64), sebelum dibagi ke engine |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LAIN_LAIN, LABA_JUAL_ASET, PROVISI_BEBAN | lapis umum | K-100 (Februari), K-63 (Maret), K-67 (Januari) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol |
| akun blok tidak hidup (K18_\*, K20_\*, K3_\*) | plant | nol (K-17) |

Upah langsung per kontrak, overhead lapangan per kontrak, upah langsung dan overhead per produk tidak punya akun sendiri (sudah tercatat menurut sifat di akun SDM, penyusutan, dan pool); untuk produk plant, jumlahnya ikut di BIAYA_DISERAP.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo plant:** kapasitas unit per bulan dengan dan tanpa shift tambahan; jam orang tersedia dengan dan tanpa operator shift tambahan; kebutuhan operator per stasiun = operator per lini × lini × (shift dasar + shift dibuka); stasiun penentu; unit keluar stasiun; harga neto per unit, laba kotor dan margin per unit; bagian variabel beban pokok dan overhead variabel per produk (bagian variabel beban pokok membagi dengan volume produksi, tidak dijaga); cek kapasitas unit, mesin, dan jam orang; cek alokasi habis; cek upah utuh; cek mutasi bahan dan barang jadi.

**Memo kontrak:** margin rencana; RAB; harga kontrak per item; buku pesanan dan kontrak baru (untuk infrastruktur, sejak bulan tanda tangan buku pesanan = nilai kontrak efektif − pendapatan kumulatif, karena nilai kontraknya terkunci; di Januari buku pesanannya nol); penanda kontrak sudah berlaku (K-111; bukan memo murni, karena menentukan kunci nilai kontrak); nilai VO dan VO sah kumulatif; porsi kurva kumulatif dan ceknya; volume dan jam per sumber daya, jam milik sendiri, utilisasi, sumber daya penentu, cek kapasitas; kebutuhan tenaga lapangan dan cek jam orang; biaya per item; margin per kontrak; termin kumulatif dan ceknya; selisih harga beli material terhadap harga acuan; bagian variabel beban pokok dan overhead variabel per kontrak; cek alokasi dan cek mutasi material.

**Memo lapis khusus:** utilisasi plant penentu; bahan standar dan varian bahan per unit; overhead per unit; beban pokok dan margin per unit terjual (jumlah keempat produk, termasuk kanal pasokan); porsi mutu tinggi dalam volume terjual; pendapatan precast dan kontrak (penjualan putus precast + pendapatan kontrak); beban bahan baku terpakai plant; beban reject (= afkir plant); persediaan plant; aset kontrak precast; cek unit keluar plant lawan unit masuk kontrak per elemen (nol); cek penjualan internal plant lawan pembelian elemen kontrak (nol bila harga beli isian sama dengan biaya per unit plant).

**Memo lapis umum:** analisis kontribusi; cek jumlah orang (jumlah orang LANGSUNG + pekerja harian kedua engine lawan kebutuhan operator plant + kebutuhan tenaga lapangan kontrak); cek biaya bersama (nol bila porsi 0,7 + 0,3 = 1).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek pembanding lapis khusus tidak dijaga status bulan, jadi nilainya tidak nol di bulan BP; abaikan):
- plant: pemakaian bahan dan biaya produksi menurut buku besar dan kartu biaya, pemakaian provisi garansi menurut buku besar;
- kontrak: aset dan liabilitas kontrak, pendapatan, dan pemakaian material menurut buku besar; biaya menurut buku besar dan kartu biaya proyek;
- lapis khusus: pemakaian bahan menurut opname, volume batching menurut tiket batch, volume menurut tiket kirim, unit dicetak menurut lembar cor.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E2.PAKAI_GL, L2.E2.GARANSI_PAKAI_GL, L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E7.ASET_KONTRAK_GL, L2.E7.LIAB_KONTRAK_GL, L2.E7.PDPT_GL, L2.E7.PAKAI_GL, L3.PRD47.PAKAI_OPNAME, L3.PRD47.M3_BATCH_TIKET, L3.PRD47.TIKET_KIRIM, L3.PRD47.UNIT_LEMBAR_COR.
Saldo awal memo: L2.E7.BUKU_PESANAN (juga penentu kontrak berlaku, K-111), L2.E7.TERMIN_KUM, L2.E7.KURVA_S_KUM.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E2` dan `E7` mengisi dimensi engine itu dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `penjualan ready mix`, `penjualan precast putus`, `pasokan ke kontrak precast`, `pemilik swasta`, `pemilik pemerintah` | K-140; nama sama dengan lingkup engine |
| produk `p` | E2 | `beton siap pakai mutu rendah`, `beton siap pakai mutu tinggi` (m3), `precast struktur`, `precast pelat dan dinding` (unit) | K-10 |
| kanal `c` | E2 | `penjualan ready mix`, `penjualan precast putus`, `pasokan ke kontrak precast` | K-10, K-142 |
| stasiun `s` | E2 | `batching`, `pencetakan precast`, `curing dan finishing` (**berurutan** hulu ke hilir); atribut basis upah `BORONG`, `JAM`, `BORONG` | K-20, K-21a, K-33 |
| bahan `m` | E2 | `semen`, `agregat`, `admixture dan air`, `besi tulangan` | K-24 sampai K-27 |
| energi `j` | E2 | `listrik plant`, `solar plant` | K-28 |
| pool `g` | E2 | `SDM tidak langsung plant`, `staf plant`, `penyusutan plant`, `listrik plant umum`, `air dan utilitas plant`, `pemeliharaan mesin plant`, `pemeliharaan bangunan plant`, `rumah tangga plant`, `mutu dan laboratorium`, `asuransi plant` (**berurutan** seperti tabel K-29) | K-29, K-30 |
| kontrak `r` | E7 | `kontrak precast gedung`, `kontrak precast infrastruktur` | B.2 |
| item `i` | E7 | `ereksi struktur`, `ereksi pelat dan dinding`, `sambungan dan grouting`; atribut basis upah `JAM`, `BORONG`, `JAM` | K-110, K-128 |
| kelas pemilik `c` | E7 | `pemilik swasta`, `pemilik pemerintah` | K-116 |
| material `m` | E7 | `elemen struktur`, `elemen pelat dan dinding`, `grout dan bahan sambung` | K-120 sampai K-123 |
| sumber daya `s` | E7 | `crane ereksi`, `trailer angkut`, `regu ereksi` | K-125 |
| pool `g` | E7 | `sdm tidak langsung lapangan`, `staf proyek`, `penyusutan alat`, `kantor lapangan`, `utilitas lapangan`, `pemeliharaan alat`, `keselamatan kerja`, `asuransi konstruksi`, `pengamanan lokasi`, `uji mutu lapangan` (**berurutan** seperti tabel K-129) | K-129, K-130 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `batching plant dan cetakan`, `truk mixer dan pompa`, `crane ereksi baru` (belanja Januari dan Februari, siap pakai Februari), `kendaraan operasional lapangan` (sudah habis disusutkan, dilepas Maret) dengan atribut `L1.11.TUJUAN=PABRIK`; `kendaraan pemasaran` (`JUAL`); `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `lahan yard sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK`, mulai Februari | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL, L2.E7.PROYEK, L2.E7.ITEM, L2.E7.KANAL, L2.E7.BAHAN, L2.E7.SUMBER, L2.E7.POOL (lewat `anggota.csv` lingkup engine); L3.PRD47.PRODUK, L3.PRD47.KANAL_PLANT, L3.PRD47.STASIUN, L3.PRD47.BAHAN_PLANT, L3.PRD47.ENERGI, L3.PRD47.KONTRAK, L3.PRD47.ITEM, L3.PRD47.PEMILIK, L3.PRD47.BAHAN_PASANG (catatannya diganti `anggota.csv`); L3.PRD47.ALIRAN hanya uraian teks, tanpa anggota.
Input (daftar anggota lapis umum): L1.1.PERIODE (dari `periode.csv`), L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS. L1.16.MAP_GL dan L1.18.ENTITAS tidak punya anggota.

Hal yang berlaku untuk tabel di atas:
- Nama yang dirujuk langsung oleh lapis khusus dan wajib persis: kanal plant `penjualan ready mix`, `penjualan precast putus`, `pasokan ke kontrak precast`; produk `precast struktur`, `precast pelat dan dinding`; stasiun `batching`, `pencetakan precast`, `curing dan finishing`; material kontrak `elemen struktur`, `elemen pelat dan dinding`, `grout dan bahan sambung`.
- Basis upah plant ditulis sebagai atribut `L2.E2.BASIS_UPAH` anggota stasiun **dan** sebagai isian L3.PRD47.BASIS_UPAH; basis upah kontrak sebagai atribut `L2.E7.BASIS_UPAH` anggota item **dan** isian L2.E7.BASIS_UPAH. Nilainya sama dan ditulis persis `JAM`, `BORONG`, atau `BULANAN`.
- Penanda rute L2.E2.TIDAK_LEWAT berisi teks persis `YA` di empat sel (dua beton siap pakai × pencetakan precast dan curing dan finishing). Sel tanpa penanda berarti stasiun dilewati.
- Kelas pemilik tiap kontrak diisi di `isian.csv` (L2.E7.PEMILIK, periode `*`) dengan nama kelas persis.
- Bulan tanda tangan dan serah terima akhir ditulis `YYYY-MM` (L3.PRD47.BULAN_TTD, L3.PRD47.BULAN_SERAH). Gedung `2026-06` (sebelum horizon, jadi tanpa uang muka di horizon) dan `2027-03`; infrastruktur `2027-02` dan `2027-12`.
- Isian teks lain: status `BP` (L1.1.STATUS); tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa; jenis fasilitas.
- Dimensi `g`, `m`, `s`, `c` dipakai kedua engine dengan daftar terpisah; huruf yang sama di dua engine berarti hal yang berbeda (stasiun plant lawan sumber daya kontrak; bahan plant lawan material kontrak; kanal plant lawan kelas pemilik).
- Isian berperiode menimpa isian `*` untuk bulan itu saja.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol atau sesuai aturan kebijakan). Pada masukan ini tidak ada pembagi dijaga yang bernilai nol pada pos laporan atau pos rinci. Jaga ini berlaku antara lain untuk:
- harga rata-rata bahan plant dan material kontrak, biaya per unit barang jadi (K-27, K-35, K-122). Elemen kontrak tanpa stok awal tetap punya penerimaan setiap bulan;
- utilisasi stasiun dan sumber daya bila jam tersedia nol; shift tambahan bila jam satu shift nol (K-22, K-22a, K-125);
- alokasi pool dan bagian mengikuti kegiatan kedua engine bila jumlah basisnya nol (K-29a, K-31, K-32, K-129a, K-131, K-132). Kontrak infrastruktur tidak punya basis apa pun di Januari, tetapi jumlah basis kedua kontrak tidak nol;
- pembagian biaya shift ke produk bila jam mesin stasiun nol (K-33 butir 2);
- upah langsung kontrak bila jam orang total kontrak nol (K-133; jumlahnya pindah ke beban menganggur, K-131);
- persentase penyelesaian bila EAC nol (K-114);
- volume pasokan bila (1 + skenario volume) nol (K-10);
- rasio memo lapis khusus, harga neto per unit, margin rencana, dan kebutuhan tenaga lapangan.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan hitung tangan memakainya apa adanya:
- plant: hasil kali (1 − reject) stasiun yang dilewati (K-21a); utilisasi kapasitas normal plant (K-31); jumlah jam orang semua produk plant (K-33 butir 3); jumlah biaya produksi (pembagi varians, K-36); volume produksi tiap produk (memo bagian variabel beban pokok);
- kontrak: (1 − markup) tiap kontrak (K-111); jumlah anggaran biaya langsung tiap kontrak (K-112); anggaran biaya langsung termasuk VO tiap kontrak (K-113), juga kontrak infrastruktur di Januari sebelum mulai; utilisasi kapasitas normal kontrak (K-131);
- lapis umum: hari kalender (dari `periode.csv`); umur aset dan masa sewa (K-62, K-64). Cicilan saldo pembuka biaya dibayar di muka dijaga: tanpa masa, cicilannya nol (K-65).
