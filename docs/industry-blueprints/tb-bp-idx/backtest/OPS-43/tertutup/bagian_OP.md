## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya pendapatan kotor kapasitas tipe alat) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS43.KAPASITAS_TUTUP | Kapasitas tidak siap per tipe (K-20 langkah 4), dalam meter, unit alat, atau m²; **termasuk** jam turun perawatan dan jam henti karena terminal; **tidak** termasuk jam henti karena pelanggan dan hari tutup. |
| L2.E5.KAP_BULAN | Kapasitas per tipe dalam satuan waktu (K-20 langkah 6) = unit tersedia × hari jual × jam operasi per hari; **sudah** dikurangi kapasitas tidak siap dan hari tutup; tidak dibatasi permintaan. |
| L2.E5.TERJUAL | Satuan waktu terjual per tipe × pelanggan (K-21), sesudah pembatasan kapasitas pro rata; **termasuk** m²-hari yang jatuh di hari bebas; **tidak** termasuk permintaan ditolak. |
| L2.E5.DITOLAK | Permintaan ditolak per tipe × pelanggan (K-21) = permintaan − terjual, dalam satuan waktu tipe itu (**bukan** ton). |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual ketiga tipe ÷ jumlah kapasitas ketiga tipe (K-21); satuan berbeda dijumlah lurus; **bukan** rata-rata okupansi per tipe. |
| L3.OPS43.TARIF_EFEKTIF | Tarif efektif per satuan waktu per tipe × pelanggan (K-10) = tarif dermaga + tarif tumpuk efektif; **sebelum** skenario harga, diskon, dan klaim; nol untuk alat; tanpa PPN. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor kapasitas per tipe × pelanggan (K-10): tambat dan tumpuk; **tidak** termasuk layanan (K-15); **sebelum** potongan dan klaim. |
| L2.E5.DISKON | Potongan per tipe × pelanggan (K-11) = pendapatan kotor kapasitas × persen diskon nota; dasarnya **tidak** termasuk layanan. |
| L2.E5.KLAIM | Klaim susut per tipe × pelanggan (K-12) = (pendapatan kotor kapasitas − potongan) × persen klaim; dasarnya **tidak** termasuk layanan. |
| L2.E5.PDPT_NETO | Pendapatan neto kapasitas per tipe × pelanggan (K-14) = kotor − potongan − klaim; **tidak** termasuk layanan; tanpa PPN. |
| L2.E5.VOL_LAYANAN | Volume layanan per lini × pelanggan (K-23), dalam kunjungan, ton, atau truk; dihitung dari satuan waktu **terjual**; truk = jumlah truk dari alat dan truk dari lapangan. |
| L2.E5.PDPT_LAYANAN | Pendapatan layanan per lini × pelanggan (K-15) = volume layanan × tarif layanan; **tidak** ada potongan, klaim, atau indeks. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per pelanggan (K-16) = pendapatan neto kapasitas semua tipe + pendapatan layanan semua lini; **tidak** dikurangi komisi dan pembayaran di muka. |
| L2.E5.DIAKUI_MUKA | Pembayaran di muka yang **diperhitungkan** bulan itu per pelanggan (K-18), mulai bulan penerimaan; **bukan** tambahan pendapatan; tidak termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** pendapatan diterima di muka per pelanggan (K-18) = lalu + diterima − diperhitungkan; **tidak** termasuk uang jaminan. |
| L2.E5.SALDO_DEPOSIT | **Saldo** uang jaminan per pelanggan (K-19) = lalu + diterima − dikembalikan − dipotong; **tidak** termasuk pembayaran di muka. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per pelanggan (K-19a) = pendapatan neto **kapasitas** × hari belum bernota ÷ hari kalender; **tidak** termasuk layanan; tanpa PPN; tidak menumpuk dari bulan lalu. |
| L3.OPS43.TON_MASUK_LAPANGAN | Ton masuk lapangan per pelanggan = m²-hari lapangan terjual × kepadatan tumpukan ÷ dwell; **tidak** termasuk ton yang ditolak; pos memo, tidak dipakai menghitung truk maupun laporan. |
| L2.E5.JAM_ORANG_T | Jam orang per tipe (K-23a) = terjual tipe × jam orang per satuan waktu; untuk alat **termasuk** jam mekanik; **tidak** termasuk jam TKBM. |
| L2.E5.JAM_MESIN_T | Jam alat per tipe (K-23a) = terjual tipe × jam alat per satuan waktu; nol untuk dermaga dan lapangan; **tidak** termasuk jam turun dan jam henti. |
| L2.E5.UPAH_VARIABEL | Upah harian dan upah TKBM (K-52) = (jam orang tipe berbasis JAM × tarif jam + ton × upah TKBM) × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L3.OPS43.F_TKBM | **Hanya** bagian upah TKBM dari pos di atas = ton bongkar muat × upah TKBM per ton × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian; sewa alat **tidak** termasuk walaupun labelnya menyebutnya. |
| L2.E5.UPAH_T | Upah langsung per tipe (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang tipe; **termasuk** gaji, upah harian, TKBM, THR, bonus, BPJS. |
| L2.E5.PAKAI_M | Pemakaian per bahan (K-24) dalam satuan (ton air, satuan suku cadang), **bukan** rupiah. |
| L2.E5.BELI_RP | Nilai pembelian per bahan (K-26) = jumlah dibeli × harga beli bulan itu; tanpa PPN; **bukan** nilai dipakai. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-27) = (saldo Rp lalu + pembelian Rp) ÷ (stok lalu + jumlah dibeli); **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan per bahan (K-27) = lalu + pembelian − pemakaian. |
| L2.E5.ENERGI_T | Biaya solar per tipe (K-28), sesudah indeks inflasi; nol untuk dermaga dan lapangan; **tidak** termasuk listrik fasilitas (pool 4). |
| L2.E5.POOL_LISTRIK_GERAK | Pool listrik, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_AIR_GERAK | Pool air dan utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah satuan waktu terjual ketiga tipe × indeks inflasi; **tidak** termasuk bagian dasar dan air bersih untuk kapal. |
| L2.E5.POOL_PEML_ALAT_GERAK | Pool pemeliharaan peralatan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat × indeks inflasi; **tidak** termasuk bagian dasar dan suku cadang. |
| L2.E5.OVH_GERAK | Bagian mengikuti kegiatan per tipe (K-29a): pool 4 dan 6 menurut jam alat, pool 5 menurut satuan waktu terjual; tanpa faktor serap. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = okupansi total ÷ okupansi normal, paling besar 1. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah langsung, dan solar. |
| L2.E5.OVH_T | Overhead per tipe (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan solar. |
| L2.E5.HPP_T | Beban pokok per tipe (K-34) = suku cadang + upah langsung + solar + overhead; **tidak** termasuk air bersih dan beban kapasitas menganggur. |
| L2.E5.HPP_Q | Beban pokok per lini layanan (K-34): **hanya** air bersih di jasa kapal; **tidak** termasuk upah TKBM (yang ada di beban pokok tipe). |
| L3.OPS43.F_PERAWATAN | Perawatan dan suku cadang = pool 6 (bagian dasar **dan** bagian mengikuti kegiatan) + nilai suku cadang yang dipakai alat; **sebelum** faktor serap; **tidak** termasuk pool 7; pos memo. |
| L3.OPS43.YIELD_PER_TON | Pendapatan bersih kedua pelanggan (kapasitas **dan** layanan) ÷ ton bongkar muat; pos memo. |
| L3.OPS43.BIAYA_PER_TON | (Beban pokok ketiga tipe + beban pokok ketiga lini layanan) ÷ ton bongkar muat; **tidak** termasuk beban kapasitas menganggur; pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM operasi, penyusutan, energi langsung, dan pool overhead tunai dicatat di akunnya masing-masing, bukan di akun `HPP`. Akun `HPP` **hanya** memuat nilai bahan yang dipakai (suku cadang alat dan air bersih); jadi saldonya bukan beban pokok penjualan di laporan (K-37). Paket ini satu engine; tidak ada eliminasi.

Hubungan kontrol yang berlaku setiap akhir bulan:
- Jumlah semua akun neraca = nol (`SALDO_LABA` sudah memuat laba tahun berjalan dan dividen).
- Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`. `IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini: isinya bagian biaya tetap yang sudah tercatat di akun SDM, penyusutan, dan pool, dicatat sekali lagi tanpa akun lawan.
- Saldo akun `HPP` = saldo pembuka persediaan bahan + nilai pembelian bahan sejak Januari (K-26) − saldo `PERS_BAHAN` akhir bulan itu.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor kapasitas, semua tipe dan pelanggan (K-10): tambat dan tumpuk, **tanpa** layanan; kredit |
| K5_PDPT_LAYANAN | pendapatan layanan, ketiga lini (K-15); kredit |
| POTONGAN, KLAIM | diskon nota (K-11), klaim susut (K-12); debit |
| ENERGI | solar (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); debit. Akun reklasifikasi: isinya sudah ada di akun SDM, penyusutan, dan pool |
| VARIANS | nol |
| JUAL_KHUSUS | beban penjualan khusus engine (K-13) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51, K-53 sampai K-55); GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | upah harian dan upah TKBM (K-52) |
| IMBALAN | K-57 |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); bisa kredit |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | K-41, K-42, K-43 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI | beban umum tunai yang diisi (K-45); enam akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | K-70, K-71, K-64; BUNGA_BANK **bruto**, sebelum bunga dikapitalisasi |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain **dan** uang jaminan pelanggan yang dipotong (K-19); kredit |
| LABA_JUAL_ASET | laba pelepasan aset tetap (K-63); kredit bila laba |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, semua akun K17_* | nol |
| HPP | nilai bahan yang dipakai (K-24, K-27): biaya bahan tipe alat (suku cadang) + biaya bahan lini jasa kapal (air bersih), masing-masing pemakaian satuan × harga rata-rata tertimbang bulan itu; debit. **Tidak** termasuk upah langsung, energi langsung, overhead, dan beban kapasitas menganggur, yang ada di akun ENERGI, K5_OPS_*, SDM, penyusutan, dan IDLE |
| KAPITALISASI_BUNGA | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi; bersaldo kredit (negatif) bila ada. Nol di paket ini (K-17) |
| PPN_MASUK, PPH25 | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): PERS_BAHAN dari K-27, K5_ASET_KONTRAK dari K-19a, K5_JAMINAN dari K-19, UM_JUAL dari K-18 (pendapatan diterima di muka; uang muka lapis umum nol), CKPN dari K-90; UTANG_BANK memuat kedua fasilitas; UM_BELI, PIUTANG_TALANGAN, K5_UTANG_PUNGUT, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per satuan waktu (tersedia dan terjual) per tipe; porsi permintaan ditolak; bagian variabel beban pokok; kebutuhan operator dan jam orang tersedia; cek kapasitas, cek jam orang, cek pembayaran di muka, cek uang jaminan, cek mutasi bahan, dan cek alokasi. Margin per tipe tidak memuat pendapatan layanan, jadi margin alat selalu negatif.

**Memo lapis khusus:** kapasitas efektif ton; load factor; satuan waktu terpakai; ton ditolak lapangan; BBM per ton (tanpa indeks inflasi); perawatan per ton; margin per ton; biaya tetap per ton; diskon per ton; klaim per ton; pendapatan per meter-jam dermaga tersedia; dan penjumlah ulang pendapatan tambat, bongkar muat, penumpukan, jasa kapal dan gerbang, pendapatan masih harus ditagih, solar, penyusutan operasi, dan klaim.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: jam tunggu kapal, jam dijadwalkan, GT-etmal menurut lembar waktu, ton menurut tally, m²-hari dan dwell menurut lot, saldo fisik dan saldo sistem lapangan, serta jam dermaga menurut nota.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS43.JAM_TUNGGU_KAPAL, L3.OPS43.JAM_DIJADWALKAN, L3.OPS43.GT_ETMAL_LEMBAR, L3.OPS43.TON_TALLY, L3.OPS43.M2_HARI_LOT, L3.OPS43.DWELL_AKTUAL, L3.OPS43.SALDO_FISIK_LAPANGAN, L3.OPS43.SALDO_SISTEM_LAPANGAN, L3.OPS43.JAM_DERMAGA_NOTA, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E5` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| tipe `t` | E5 | `dermaga tambat`, `alat bongkar muat`, `lapangan penumpukan`; atribut `L2.E5.BASIS_UPAH` = `BULANAN`, `JAM`, `BULANAN` | K-20 sampai K-34 |
| pelanggan `c` | E5 | `pemilik barang kontrak`, `pemilik barang spot` | "kanal" lapis umum; K-10 sampai K-19a, K-41, K-43, K-80, K-90 |
| lini layanan `q` | E5 | `jasa kapal`, `bongkar muat`, `timbang dan gerbang` | K-15, K-23 |
| bahan `m` | E5 | `air bersih`, `suku cadang alat` | K-24 sampai K-27 |
| energi `j` | E5 | `solar` | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `dermaga dan lapangan`, `alat bongkar muat utama`, `perlengkapan lapangan baru` (ketiganya `PABRIK`), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `alat angkat sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL (lewat `anggota.csv` lingkup E5); L3.OPS43.UNIT_TIPE, L3.OPS43.KANAL, L3.OPS43.LAYANAN, L3.OPS43.BAHAN, L3.OPS43.JENIS_ENERGI (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama ketiga tipe, ketiga lini layanan, kedua bahan, dan `solar` dirujuk langsung oleh lapis khusus (K-23, K-23a, K-24, K-28), jadi harus persis. Nama pelanggan tidak dirujuk.
- Urutan pool menentukan isi dan basis alokasinya (K-29).
- Dimensi perjanjian konsesi dan judul konten tidak diberi anggota (K-17).
- Isian teks lain: status `BP`; basis upah; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini semuanya tidak nol: hari jual × jam operasi (K-20), jumlah permintaan dan kapasitas per tipe (K-21), jam per etmal (K-10a), dwell (K-10b, K-23), jam tambat × meter per kapal, ton per truk (K-23), stok lalu + jumlah dibeli (K-27), jumlah jam alat dan jumlah satuan waktu terjual (K-29a), jumlah basis tiap pool (K-32), dan ton bongkar muat (pos per ton di O).

Yang bernilai nol pada masukan ini hanya tarif neto kapasitas tipe alat, pembagi persen margin per tipe. Pos itu memo dan tidak diminta.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol: okupansi normal (0,75; K-31), jumlah jam orang semua tipe (K-33), hari kalender, umur aset, dan masa sewa (K-62, K-64). Pos upah TKBM (O.1) juga dibagi dengan jumlah upah harian dan TKBM, yang tidak nol; hasilnya sama dengan definisi di O.1. Masa pembayaran di muka wajib diisi pada bulan ada penerimaan (K-18).
