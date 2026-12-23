## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Pos per moda atau per moda × kanal ditulis untuk semua anggota; yang tidak berisi bernilai nol. Pos bernama sama di E6 dan E1 adalah pos berbeda.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS39.CW_SHIPMENT | Berat ditagih per shipment (K-10) = yang lebih besar antara berat aktual dan berat volumetrik; **sebelum** dibatasi kapasitas ruang; kg per satu shipment, bukan jumlah bulan. |
| L3.OPS39.HARGA_SHIPMENT | Tarif jual per shipment (K-13) = sell rate × muatan efektif; **tidak** termasuk skenario harga, biaya tambahan, jam lewat, dan potongan. |
| L3.OPS39.BUY_SHIPMENT | Tarif beli per shipment (K-13) = buy rate × muatan efektif; dihitung untuk satu shipment penuh dan **tidak** dikalikan porsi carrier. |
| L2.E6.VOL_SENDIRI | Shipment dilayani armada sendiri (K-12) = shipment terjual × (1 − porsi carrier); nol untuk moda carrier. |
| L2.E6.PDPT_KOTOR | Pendapatan tarif dasar (K-13) = shipment terjual × tarif jual; **termasuk** shipment yang diangkut carrier; **tidak** termasuk biaya tambahan, jam lewat, dan PPN; sebelum potongan dan klaim. |
| L2.E6.PDPT_TAMBAHAN | Biaya tambahan ditagih (K-14) = **seluruh** shipment terjual × biaya tambahan per shipment; **tidak** termasuk jam lewat. |
| L2.E6.DISKON | Potongan (K-15) = pendapatan tarif dasar × persen potongan; dasarnya **tanpa** biaya tambahan; **tidak** termasuk klaim; angka positif. |
| L2.E6.PDPT_NETO | Pendapatan neto freight (K-16) = tarif dasar + tambahan + jam lewat − potongan − klaim; **tidak** termasuk pendapatan jasa E1 dan klaim asuransi yang pulih; **tidak** dikurangi beban carrier dan komisi. |
| L2.E6.SEWA_VENDOR | Beban carrier dan vendor per moda (K-25) = shipment dilayani pihak ketiga × tarif beli; tidak diindeks; **tidak** termasuk biaya jasa E1. |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per moda (K-18) = unit tersedia × (hari kerja + libur beroperasi − hari tidak siap); nol untuk moda carrier. |
| L2.E6.JARAK_TOTAL | Km total per moda (K-20) = km bermuatan armada sendiri ÷ (1 − porsi km kosong); **termasuk** km kosong; **tidak** termasuk shipment yang diserahkan ke vendor. |
| L2.E6.PAKAI | Pemakaian per moda × input (K-21); **termasuk** selisih pemakaian; satuan input, bukan rupiah. |
| L2.E6.BELI_UNIT | Jumlah solar serta pelumas dan ban dibeli (K-22) = pemakaian + target stok − stok lalu, minimal nol; satuan input, bukan rupiah. |
| L2.E6.HARGA_RATA | Harga rata-rata tertimbang per input (K-23), dari saldo lalu + pembelian; **bukan** harga beli bulan itu. |
| L2.E6.SALDO_BAHAN | Saldo Rp akhir per input (K-23); **tidak** termasuk PPN dan kasbon. |
| L2.E6.BEBAN_SERVIS | Servis per moda (K-26) = (km total × servis per km + unit × servis per unit) × indeks inflasi; **tidak** termasuk perbaikan darurat, ban dan pelumas, dan pool pemeliharaan armada. |
| L2.E6.BEBAN_UJ | Uang jalan per moda (K-24) = shipment armada sendiri × uang jalan × indeks inflasi; **tidak** termasuk biaya rute dan premi pengemudi; dibayar tunai lewat kasbon, jadi tidak berakrual, berutang, atau berPPN masukan. |
| L2.E6.UPAH_VARIABEL | Upah harian dan premi pengemudi E6 (K-52), sudah × indeks upah; **tidak** termasuk borongan gudang E1, gaji bulanan, THR, bonus, BPJS, dan uang jalan; tanpa biaya shift; sebelum porsi bersama. |
| L2.E6.UPAH_ARMADA | Upah pengemudi per moda (K-33) = 45% × **seluruh** biaya SDM LANGSUNG (termasuk upah harian kedua engine, THR, bonus, BPJS); **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E6.UTIL_ARMADA | Utilisasi armada (K-19) = unit-hari terpakai ÷ unit-hari siap; **tidak** memuat shipment vendor dan tidak dibatasi 1. |
| L2.E6.FAKTOR_SERAP | Faktor serap E6 (K-31) = min(1; utilisasi armada ÷ 0,80). |
| L2.E6.IDLE | Beban kapasitas menganggur E6 (K-31) = bagian tetap pool dasar yang tidak terserap; **tidak** termasuk bagian bertarif, upah pengemudi, dan beban menganggur E1. |
| L2.E6.OVH_ARMADA | Overhead per moda (K-32) = alokasi (variabel + tetap terserap) sembilan pool + bagian bertarif; **tidak** termasuk upah pengemudi, servis, dan beban menganggur. |
| L2.E6.HPP | Beban pokok per moda (K-37), semua komponennya; **tidak** termasuk beban kapasitas menganggur. |
| L3.OPS39.GP_PER_KG | (Pendapatan neto freight per shipment − beban pokok per shipment) ÷ jumlah muatan efektif kedua kanal. Per moda: pendapatan neto (K-16) dan beban pokok (K-37) masing-masing dijumlah atas kanal lalu dibagi shipment terjual kedua kanal; pembaginya adalah muatan efektif **per shipment** pelanggan kontrak **ditambah** pelanggan spot (K-11), dijumlah apa adanya tanpa ditimbang shipment. **Tidak** memuat beban menganggur. |
| L3.OPS39.M3_KONSOL | M3 konsolidasi per kanal (K-150) = shipment LCL yang diisi × m3 per shipment; **sebelum** porsi yang ditangani dan **sebelum** skenario volume. |
| L2.E1.VOL_JUAL_BP | M3 keluar gudang per kanal (K-110) = m3 konsolidasi × porsi ditangani × (1 + skenario volume); faktor skenario hanya sekali. |
| L2.E1.BELI_UNIT | M3 diterima (K-122) = kebutuhan ÷ (1 − selisih terima); **termasuk** m3 selisih terima; **bukan** m3 konsolidasi K-150. |
| L2.E1.STOK_UNIT | Isi gudang akhir (K-122), m3; milik pelanggan, tanpa nilai rupiah. |
| L2.E1.UNIT_AKTIVITAS | M3 ditangani per aktivitas (K-121) = m3 diterima × porsi masuk + m3 keluar × porsi keluar. |
| L2.E1.UTILISASI | Utilisasi per aktivitas (K-121) = yang terbesar dari rasio jam alat, rasio kapasitas m3, dan rasio jam orang; **tidak** memuat utilisasi ruang. |
| L2.E1.UPAH_VARIABEL | Upah borongan gudang E1 (K-52) = m3 stuffing × tarif borongan × indeks upah; **tidak** termasuk upah harian dan premi E6 dan gaji bulanan; tanpa biaya shift; sebelum porsi bersama. |
| L2.E1.OVH_GERAK | Bagian mengikuti kegiatan ketiga pool gudang (K-129a) = (12.000 + 1.500 + 9.000) × jam alat × indeks inflasi; **tanpa** faktor serap. |
| L2.E1.FAKTOR_SERAP | Faktor serap E1 (K-131) = min(1; max(utilisasi penentu, utilisasi ruang) ÷ 0,80). |
| L2.E1.IDLE | Beban kapasitas menganggur E1 (K-131); **tidak** termasuk bagian bertarif, upah gudang, dan beban menganggur E6. |
| L2.E1.BIAYA_LAYAN | Biaya layan gudang (K-137) = upah gudang (55% SDM LANGSUNG, K-133) + biaya gudang (K-132); **tidak** termasuk beban menganggur dan beban pokok jasa. |
| L3.OPS39.VOL_KEPABEANAN | Volume jasa kepabeanan (K-151) = 55% × (FCL + LCL + udara), kedua kanal; **tidak** termasuk darat dan pickup. |
| L3.OPS39.VOL_AGEN | Volume jasa agen tujuan (K-151) = 30% × (FCL + LCL + udara + darat), kedua kanal; **tidak** termasuk pickup. |
| L2.E1.PDPT_JASA | Pendapatan per jasa (K-111) = volume × tarif; tidak diindeks, tanpa PPN; **tidak** termasuk pendapatan freight dan talangan. |
| L2.E1.HPP_JASA | Beban pokok per jasa (K-111) = volume × biaya per unit × indeks inflasi; **tidak** termasuk biaya layan gudang dan beban carrier. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif). Beban dicatat **menurut sifat** dan **sebelum** dibagi ke engine: gaji pengemudi dan kru gudang di akun SDM, penyusutan di akun PENY dan PENY_ROU. Tidak ada eliminasi antar-engine.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah akun laba rugi **tanpa IDLE** = − laba bersih kumulatif. IDLE hanya menunjukkan bagian overhead yang tidak terserap; biayanya sudah ada di akun sifatnya, jadi jangan dijumlahkan lagi.

| Akun | Engine | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| ARM_PDPT_DASAR | E6 | pendapatan tarif dasar (K-13), sebelum potongan dan klaim; kredit |
| ARM_PDPT_TAMBAHAN, ARM_PDPT_LEWAT | E6 | biaya tambahan ditagih; jam lewat (K-14); kredit |
| POTONGAN, KLAIM | E6 saja | K-15; debit |
| ARM_PDPT_KLAIM | E6 | klaim asuransi yang pulih (K-27); kredit |
| PDPT_JASA | E1 | pendapatan ketiga jasa (K-111); kredit |
| HPP_JASA | E1 | beban pokok ketiga jasa (K-111) |
| ARM_SEWA_VENDOR | E6 | beban carrier dan vendor semua moda (K-25) |
| ARM_BBM, ARM_BAHAN_AWAT | E6 | beban solar; beban pelumas dan ban (K-23) |
| ARM_SERVIS, ARM_DARURAT | E6 | K-26; perbaikan darurat bruto (K-27) |
| ARM_UJ, ARM_RUTE | E6 | uang jalan; biaya rute (K-24) |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_TELEMATIKA, OVH_ARM_RT | E6 | pool 4, 5, 7, 9 (K-29), penuh sebelum faktor serap |
| OVH_ARM_BENGKEL, OVH_ARM_UTILITAS | E6 | pool 6 dan 8: bagian dasar **+** bagian bertarif (K-29a) |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT | E1 | pool 4, 5, 6: bagian dasar **+** bagian bertarif (K-129a) |
| GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | E1 | pool 7 sampai 10 (K-129) |
| IDLE | E6 + E1 | beban kapasitas menganggur **kedua** engine (K-31, K-131); hanya Februari berisi, 47.509.181 |
| JUAL_KHUSUS | E6 | beban penjualan khusus engine (K-17) |
| GAJI_POKOK | umum | gaji bulanan termasuk tunjangan dan lembur, kelima kelompok (K-51); tanpa upah harian |
| UPAH_HARIAN | E6 + E1 | upah harian dan premi E6 + borongan E1 (K-52) |
| THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | umum | beban akrual kelima kelompok (K-53 sampai K-55), bukan pembayarannya |
| IMBALAN | umum | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| KOMISI, PROMOSI, LISTING | umum | K-41, K-42, K-43 |
| CKPN_BEBAN | umum | beban kerugian piutang (K-90); saldonya kredit di ketiga bulan |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | umum | beban umum tunai yang diisi (K-45), jumlah kedua departemen; tujuh akun GA lain nol |
| JASA_MANAJEMEN | umum | alokasi biaya bersama antarentitas (K-45), 5 juta per bulan |
| AMORT_PREPAID | umum | K-65 |
| PENY, PENY_ROU | umum | penyusutan register semua tujuan (K-62); penyusutan aset hak guna (K-64) |
| BUNGA_BANK, BUNGA_SEWA | umum | bunga pinjaman (K-70); bunga sewa (K-64) |
| PDPT_BUNGA, LAIN_LAIN | umum | input bulanan (K-100); kredit |
| LABA_JUAL_ASET | umum | laba pelepasan aset register (K-63); kredit |
| PROVISI_BEBAN | umum | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | umum | K-83, K-85 |
| PPN_MASUK, PPH25 | umum | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | umum | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | umum | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | umum | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| ARM_PERS_OPS, ARM_UM_OPS, ARM_PIUTANG_KLAIM | E6 | persediaan solar, pelumas dan ban (K-23); kasbon (K-24); piutang klaim asuransi (K-27) = klaim bulan itu ditambah sisa klaim bulan lalu yang belum cair |
| PIUTANG_TALANGAN | umum | piutang dana talangan (K-93a) |
| ASET_TETAP, AKUM, ADP | umum | harga perolehan, akumulasi penyusutan (kredit), aset dalam penyelesaian (nol) |
| akun neraca lain yang berisi | umum | saldo pos itu: KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI (uang muka pemasok), PREPAID, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, UM_JUAL (uang muka pelanggan), AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| akun yang nol di ketiga bulan | E1 | PENJ_DAGANG, PROMO_RAFAKSI, RETUR, HPP, RUSAK_RETUR, SUSUT_SELISIH, AFKIR, BEBAN_NRV, BEBAN_KLAIM_TOLAK, PENGURANG_PRINSIPAL, PERS_DAGANG, PENYISIHAN_PERS, PIUTANG_PRINSIPAL, UM_PRINSIPAL, UTANG_PEMBIAYAAN, BEBAN_BUNGA_STOK, KIRIM_BBM, KIRIM_PERAWATAN, KIRIM_TOL, KIRIM_JASA, BIAYA_SALURAN, BEBAN_GARANSI, VARIANS_GUDANG (K-112) |
| akun yang nol di ketiga bulan | E6 | ARM_TANGANI, ARM_INPUT_LAIN, ARM_DOCKING, ARM_ASET_UNIT, ARM_AMORT_DOCKING, ARM_PENY_UNIT, VARIANS |
| akun yang nol di ketiga bulan | umum | KIRIM, PPH_FINAL, UTANG_PPH_FINAL, SELISIH_KURS, DERIVATIF, DERIVATIF_LR, KAS_DIBATASI_LAIN |

Akun HPP nol karena hanya memuat beban pokok **barang**; beban pokok laporan (K-100) tersebar di akun sifat di atas.

### O.3 Pos memo yang tidak memengaruhi laporan

Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** porsi unit kelolaan dilepas serta harga perolehan pembelian yang dilepas, yang masih dimiliki, dan yang disusutkan (semuanya nol, K-28), kapasitas shipment per bulan, km kosong, unit-hari menganggur, pendapatan, beban pokok, dan margin per shipment dan per unit-hari, bagian variabel beban pokok, titik pesan ulang, hari isi gudang, margin dan kontribusi per m3 (harga nol), biaya layan per m3, cek hari klaim (nol selama hari klaim tidak melebihi hari kalender bulan itu ditambah bulan lalu; nol di ketiga bulan, K-27), dan semua cek kapasitas, mutasi, serta alokasi.

**Memo lapis khusus** (per bulan):
- Isi kontainer terhadap kapasitas = muatan efektif ÷ kapasitas ruang (K-11).
- GP per shipment per moda = pembilang GP per kg di O.1. GP menurut penawaran per moda = jumlah atas kanal dari shipment × (sell rate − buy rate) × muatan efektif.
- Pendapatan usaha jasa forwarding menurut lapis khusus hanya memuat pendapatan neto freight (6.197.236.672 di Januari) dan **tidak** memuat pendapatan jasa; biaya pihak ketiga menurut lapis khusus hanya memuat beban carrier. Jangan memakainya sebagai pendapatan atau beban pokok laporan; pakai K-100.
- Beban trucking, handling, dan pelabuhan = beban vendor pickup + beban pokok ketiga jasa + biaya layan gudang.
- Piutang talangan menurut model = K-93a. Akrual biaya carrier = 8% × beban carrier semua moda; memo saja, **tidak** masuk akrual K-66.
- Biaya aktual dikurangi biaya dibebankan = − beban carrier, karena biaya aktual kosong; abaikan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: saldo talangan dan akrual carrier menurut buku besar, biaya carrier per nomor shipment, biaya aktual carrier, m3 diterima gudang, unit menurut register, pemakaian input, nilai buku unit kelolaan, beban pokok, unit-hari menurut log, dan persediaan menurut buku besar. Cek volume LCL lawan terima gudang bertulis galat di keluaran mesin; itu cek memo dan tidak memengaruhi laporan. Cek GP final lawan GP penawaran wajar tidak nol, karena GP final memuat biaya tambahan, potongan, dan overhead.
Input (kosong pada bulan BP): L3.OPS39.TALANGAN_GL, L3.OPS39.BIAYA_PER_SHIPMENT, L3.OPS39.BIAYA_AKTUAL_CARRIER, L3.OPS39.AKRUAL_CARRIER_GL, L3.OPS39.M3_GUDANG_TERIMA, L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL, L2.E1.STOK_AKTUAL_GL.
Input memo: L3.OPS39.PORSI_BELUM_TAGIH.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E6, E1 | `pelanggan kontrak`, `pelanggan spot` | satu daftar dipakai bersama (K-156) |
| moda `v` | E6 | `laut FCL`, `laut LCL konsolidasi`, `udara`, `darat dan domestik`, `pickup dan trucking lokal` | K-10 sampai K-37; nama dirujuk aliran antar-engine (K-150, K-151), wajib persis |
| input operasi `m` | E6 | `solar` (`L2.E6.JENIS_INPUT=BBM`, liter), `pelumas dan ban` (`L2.E6.JENIS_INPUT=PERAWATAN`) | K-21 sampai K-23 |
| pool `g` | E6 | `sdm tidak langsung`, `staf operasi`, `penyusutan operasi`, `asuransi armada`, `izin dan lisensi`, `pemeliharaan armada`, `sistem pelacakan`, `utilitas operasi`, `rumah tangga operasi` | **wajib sembilan, berurutan** seperti tabel K-29 |
| produk `p` | E1 | `kargo konsolidasi` | m3 milik pelanggan |
| aktivitas `s` | E1 | `terima dan cek`, `simpan dan konsolidasi` (keduanya `L2.E1.BASIS_UPAH=BULANAN`), `stuffing dan muat` (`L2.E1.BASIS_UPAH=BORONG`) | K-120, K-121, K-52 |
| jasa `v` | E1 | `jasa kepabeanan dan dokumen`, `jasa agen tujuan`, `jasa handling konsolidasi` | K-111, K-151 |
| pool `g` | E1 | `SDM tidak langsung`, `staf gudang`, `penyusutan gudang`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi gudang dan kargo` | **wajib sepuluh, berurutan** seperti tabel K-129 |
| prinsipal `r` | E1 | tidak ada anggota | K-112 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `armada pickup`, `bangunan gudang konsolidasi`, `forklift dan rak gudang`, `forklift baru` (keempatnya `PABRIK`), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor dan sistem` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `perluasan gudang konsolidasi` (`L1.12.TUJUAN_SEWA=PABRIK`) | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL, L2.E1.PRODUK, L2.E1.KANAL, L2.E1.AKTIVITAS, L2.E1.LAYANAN, L2.E1.POOL, L2.E1.PRINSIPAL, L3.OPS39.ARMADA, L3.OPS39.KANAL, L3.OPS39.KANAL_E1, L3.OPS39.PRODUK_E1, L3.OPS39.AKTIVITAS_E1, L3.OPS39.LAYANAN_E1 (semuanya lewat `anggota.csv`).

Isian teks lain: status `BP`; tanggal perolehan, bulan siap, bulan lepas, dan bulan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol):
- bernilai nol di masukan ini: shipment per hari per unit keempat moda carrier (K-19, unit-hari terpakainya nol); unit-hari siap per moda carrier (hanya memo); ukuran titik antar dan kapasitas muat gudang (K-112); harga jual barang E1 (margin persen, memo); unit kelolaan akhir bulan lalu semua moda (porsi unit dilepas dan nilai buku per unit, K-28);
- tidak nol di masukan ini: 1 − porsi km kosong (K-20), stok lalu + jumlah dibeli tiap input (K-23), jumlah unit-hari siap semua moda (K-19, K-29a), jumlah basis tiap pool kedua engine, jam tersedia, kapasitas m3, dan jam orang tersedia tiap aktivitas, kapasitas ruang (K-121), jam alat gudang (K-129a), isi gudang lalu + m3 diterima layak (K-122), shipment terjual dan muatan efektif per moda (GP per kg, O.1).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan); semuanya tidak nol di masukan ini: jumlah kebutuhan awak semua moda (K-33), jam orang gudang (K-133), 1 − selisih terima (K-122), utilisasi normal kedua engine (K-31, K-131), umur aset, masa sewa, masa manfaat biaya dibayar di muka, dan hari kalender.
