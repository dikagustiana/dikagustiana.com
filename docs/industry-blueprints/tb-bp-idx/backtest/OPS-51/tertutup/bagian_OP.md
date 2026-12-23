## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel tanpa isian (misalnya gas untuk ekstrakurikuler) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS51.SISWA_LANJUT | Siswa lanjut per golongan (K-21a) = siswa awal isian × (1 − porsi lulus) × (1 − porsi keluar); **tidak** termasuk siswa baru; **sebelum** pembatasan kursi. |
| L3.OPS51.SISWA_BARU | Siswa baru per golongan (K-21a) = pendaftar × porsi layak × konversi; **sebelum** pembatasan kursi, jadi termasuk yang akhirnya ditolak. |
| L3.OPS51.SISWA_DIMINTA | Siswa diminta per golongan (K-21a) = siswa lanjut + siswa baru; **bukan** siswa terisi; **tidak** termasuk skenario volume. |
| L3.OPS51.UP_BULAN | Uang pangkal per siswa per bulan per golongan (K-10) = uang pangkal ÷ (tahun studi × 12); **sebelum** potongan; tarif per siswa, **bukan** jumlah rupiah yang diperhitungkan. |
| L3.OPS51.TARIF_EFEKTIF | Tarif kursi per bulan per golongan (K-10) = SPP + uang pangkal per bulan; **sebelum** potongan dan skenario harga. |
| L3.OPS51.UANG_PANGKAL_TERIMA | Uang pangkal diterima tunai per golongan (K-18) = uang pangkal × siswa baru; **tidak** dikurangi potongan dan **tidak** dikurangi calon yang ditolak; bukan pendapatan. |
| L3.OPS51.HONOR_PER_KURSI | Honor jam lebih per kursi per bulan (K-52) = jam lebih per rombongan × honor per jam ÷ kursi per rombongan; **sebelum** indeks upah; **tidak** termasuk honor pelatih dan gaji. |
| L2.E5.KAP_BULAN | Kapasitas per jenis (K-20) = unit tersedia; **tidak** berkurang oleh hari tutup; **tidak** dibatasi permintaan. |
| L2.E5.TERJUAL | Unit terisi per jenis × golongan (K-21), **sesudah** pembatasan kapasitas pro rata; tidak dibulatkan. |
| L2.E5.DITOLAK | Permintaan − terisi per jenis × golongan (K-21); nol bila kapasitas cukup. |
| L2.E5.OKUPANSI_TOTAL | Okupansi gabungan (K-21) = jumlah terisi ÷ jumlah kapasitas, kursi dan tempat tidur dijumlah lurus; **bukan** rata-rata dua okupansi. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor per jenis × golongan (K-10) = terisi × tarif; kursi **termasuk** uang pangkal per bulan; **sebelum** potongan; **tidak** termasuk kegiatan. |
| L2.E5.DISKON | Potongan per jenis × golongan (K-11) = pendapatan kotor kursi × persen potongan, **termasuk** atas bagian uang pangkal; nol untuk tempat tidur. |
| L2.E5.PDPT_NETO | Pendapatan neto per jenis × golongan (K-14) = kotor − potongan; **tidak** termasuk kegiatan; **tidak** dikurangi uang pangkal yang diperhitungkan. |
| L2.E5.VOL_LAYANAN | Volume kegiatan per lini × golongan (K-23) = kursi **terisi** × angka per siswa; **tidak** memuat penghuni asrama dan calon yang ditolak. |
| L2.E5.PDPT_LAYANAN | Pendapatan kegiatan per lini × golongan (K-15) = volume × tarif; tanpa potongan. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per golongan (K-16) = kursi + tempat tidur + kegiatan; **tidak** ditambah uang pangkal diterima dan **tidak** dikurangi yang diperhitungkan. |
| L2.E5.DIAKUI_MUKA | Uang pangkal yang diperhitungkan per golongan (K-18) = jumlah cicilan ÷ 36 atas penerimaan sejak Januari 2027, termasuk penerimaan bulan itu; **tidak** termasuk cicilan atas saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** uang pangkal diterima di muka per golongan (K-18) = lalu + diterima − diperhitungkan; saldo pembuka tetap terbawa utuh. |
| L2.E5.JAM_ORANG_T | Jam orang per jenis (K-23a) = unit terisi × jam orang per unit; **bukan** jam menurut jumlah rombongan; **tidak** termasuk jam lebih. |
| L2.E5.JAM_MESIN_T | Jam alat per jenis (K-23a) = unit terisi × jam alat per unit. |
| L2.E5.UPAH_VARIABEL | Honor borongan (K-52) = (kursi terisi × honor jam lebih per kursi + peserta ekstrakurikuler × honor pelatih) × indeks upah; **tidak** termasuk gaji, lembur, THR, bonus, BPJS; engine tanpa biaya shift. |
| L2.E5.UPAH_T | Upah langsung per jenis (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang; **termasuk** honor jam lebih, honor pelatih, THR, bonus, BPJS; **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E5.PAKAI_M | Pemakaian per bahan dalam satuan (K-24); **bukan** rupiah; **tidak** termasuk pengisian stok. |
| L2.E5.BELI_RP | Nilai pembelian per bahan (K-26) = pembelian satuan × harga beli bulan itu; tanpa PPN; **bukan** nilai pemakaian. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-27) = (saldo Rp lalu + pembelian Rp) ÷ (stok lalu + satuan dibeli); **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan per bahan akhir bulan (K-27) = lalu + pembelian − pemakaian pada harga rata-rata. |
| L2.E5.ENERGI_Q | Energi langsung per kegiatan (K-28) = volume × gas per peserta × harga gas × indeks inflasi; hanya katering yang tidak nol; **tidak** termasuk pool listrik. |
| L2.E5.POOL_LISTRIK_GERAK | Pool listrik, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_AIR_GERAK | Pool air, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah unit terisi (kursi + tempat tidur) × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_PEML_ALAT_GERAK | Pool pemeliharaan peralatan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.OVH_GERAK | Bagian mengikuti kegiatan ketiga pool per jenis (K-29a); **tidak** termasuk alokasi bagian dasar. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = min(1; okupansi total ÷ okupansi normal). |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian variabel, bagian mengikuti kegiatan, dan upah langsung. |
| L2.E5.OVH_T | Overhead per jenis (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah langsung dan beban kapasitas menganggur. |
| L2.E5.HPP_T | Beban pokok per jenis (K-34) = upah langsung + overhead; **tidak** termasuk beban pokok kegiatan dan beban kapasitas menganggur. |
| L2.E5.HPP_Q | Beban pokok per kegiatan (K-34) = bahan + energi langsung; **tidak** termasuk honor pelatih dan overhead, jadi ekstrakurikuler nol. |
| L3.OPS51.F_SPP | Bagian SPP dari pendapatan neto kursi, jumlah kedua golongan = pendapatan neto kursi golongan × SPP ÷ tarif kursi (SPP + uang pangkal per bulan) golongan itu; **sesudah** potongan; **tidak** termasuk bagian uang pangkal, asrama, dan kegiatan. Pos memo. |
| L3.OPS51.F_GURU | Upah langsung jenis kursi kelas (K-33) saja = biaya SDM kelompok LANGSUNG (K-58) × porsi jam orang kursi kelas; angkanya sama dengan baris `kursi kelas` pada pos L2.E5.UPAH_T. Honor jam lebih dan honor pelatih (K-52, sesudah indeks upah) sudah ada di dalamnya menurut porsi itu dan **tidak** ditambahkan lagi. **Tidak** termasuk upah langsung asrama. Pos memo, tidak masuk laba rugi. |
| L3.OPS51.BIAYA_PER_KURSI | (Beban pokok kedua jenis + beban pokok ketiga kegiatan + beban kapasitas menganggur) ÷ (kursi tersedia + **tempat tidur** tersedia); pembaginya unit tersedia, **bukan** unit terisi. Pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok. Pemakaian bahan dicatat di akun HPP dan mengurangi akun persediaan. Beban kapasitas menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Paket ini satu engine; tidak ada eliminasi.

Kontrol TB: (1) jumlah semua akun neraca = 0, dengan SALDO_LABA yang sudah memuat laba tahun berjalan; PPH25 dan PPN_MASUK termasuk akun neraca. (2) Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan: ia mencatat ulang bagian overhead tetap yang tidak terserap, yang biayanya sudah ada di akun SDM, penyusutan, dan K5_OPS_*.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor kursi dan tempat tidur, kedua golongan (K-10); kredit; **tidak** termasuk kegiatan |
| K5_PDPT_LAYANAN | pendapatan ketiga kegiatan (K-15); kredit |
| POTONGAN | potongan saudara dan beasiswa (K-11); debit |
| KLAIM, VARIANS | nol |
| ENERGI | gas katering (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7, 8, 9, 10 (K-29); asuransi nol |
| IDLE | beban kapasitas menganggur (K-31) |
| JUAL_KHUSUS | beban penjualan khusus engine (K-13) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51, K-53 sampai K-55); GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | honor borongan: honor jam lebih dan honor pelatih (K-52) |
| IMBALAN | K-57 |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90) |
| PROMOSI | K-42 |
| KIRIM, KOMISI, LISTING | nol |
| GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI | beban umum tunai yang diisi (K-45); tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | K-70, K-71, K-64 |
| PDPT_BUNGA, LAIN_LAIN | input bulanan; kredit |
| LABA_JUAL_ASET | laba pelepasan aset (K-63); kredit bila laba |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (manfaat = kredit) |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |
| HPP | **hanya** pemakaian bahan dalam Rp (K-24, K-27): bahan katering + buku dan seragam = pemakaian × harga rata-rata; debit; **tanpa** gas katering, upah, honor, overhead, dan beban menganggur, walaupun nama akunnya beban pokok. Pemeriksaan silang: isinya = saldo pembuka PERS_BAHAN + jumlah pembelian bahan (K-26) sejak Januari − saldo PERS_BAHAN akhir bulan itu. |
| KAPITALISASI_BUNGA | nol (K-17); pengurang beban bunga untuk bunga yang dikapitalisasi, kredit bila berisi; BUNGA_BANK tetap mencatat bunga penuh |
| PPH25, PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29) dan jumlah PPN masukan (nol); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| UTANG_PPN | − (saldo PPN bertanda + saldo akun PPN_MASUK) = nol |
| UM_JUAL | − saldo uang pangkal diterima di muka, kedua golongan (K-18) |
| PERS_BAHAN | saldo persediaan kedua bahan (K-27) |
| akun neraca lain | saldo neraca pos itu (aset debit; CKPN, AKUM, liabilitas, dan ekuitas kredit) |
| semua akun K17_* serta K5_JAMINAN, K5_UTANG_PUNGUT, K5_ASET_KONTRAK, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV | nol (K-17, K-19) |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** okupansi per jenis, porsi ditolak, tarif neto dan pendapatan per unit, margin per jenis, biaya per unit tersedia dan terisi, bagian variabel beban pokok, kebutuhan pekerja dan jam orang tersedia, serta semua cek engine.

**Memo lapis khusus:** retensi; porsi ditolak; SPP bruto dan SPP efektif per siswa; jam guru dibutuhkan (jumlah rombongan × jam pelajaran); guru setara penuh waktu (seluruh kelompok LANGSUNG, termasuk pengasuh) dan siswa per guru; biaya guru per kursi (= upah langsung jenis kursi kelas, K-33, ÷ kursi tersedia; honor jam lebih tidak ditambahkan lagi); margin kegiatan per siswa; pendapatan per kursi dan per siswa per tahun; margin per kursi tersedia per tahun; penyusutan per kursi; pendapatan uang pangkal diakui (= jumlah uang pangkal yang diperhitungkan, bukan bagian uang pangkal di pendapatan kursi); pendapatan kegiatan dan asrama; beban kegiatan (bahan + honor pelatih tanpa indeks upah); uang pangkal diterima di muka; piutang SPP (= seluruh piutang usaha); dan pos berlabel penyusutan gedung (isinya nilai buku seluruh aset tetap).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: kuota penerimaan resmi, siswa menurut sistem akademik, siswa lunas, siswa menunggak, dan jam mengajar tercatat.
Peta GL dan saldo GL aktual (L1.16.MAP_GL, L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS51.KUOTA_PPDB, L3.OPS51.SISWA_SISTEM, L3.OPS51.SISWA_LUNAS, L3.OPS51.SISWA_MENUNGGAK, L3.OPS51.JAM_MENGAJAR_CATAT, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| jenis kapasitas `t` | E5 | `kursi kelas` (atribut `L2.E5.BASIS_UPAH=BORONG`), `tempat tidur asrama` (`BULANAN`) | K-10, K-20 sampai K-23a, K-29a sampai K-34 |
| golongan `c` | E5 | `siswa reguler`, `siswa beasiswa` | kanal lapis umum; K-10 sampai K-18, K-21, K-80, K-90 |
| kegiatan `q` | E5 | `ekstrakurikuler`, `katering`, `buku dan seragam` | K-15, K-23, K-24, K-28, K-52 |
| bahan `m` | E5 | `bahan katering`, `buku dan seragam` | K-24 sampai K-27; bahan `buku dan seragam` bernama sama dengan lininya |
| energi `j` | E5 | `gas` | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50 |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | K-62, K-64 |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `gedung sekolah dan asrama`, `perlengkapan kelas dan laboratorium`, `ruang kelas tambahan` (ketiganya `PABRIK`), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `bus antar jemput sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L3.OPS51.UNIT_TIPE, L3.OPS51.KANAL, L3.OPS51.LAYANAN, L3.OPS51.BAHAN, L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama jenis kapasitas, kegiatan, dan bahan dirujuk langsung oleh lapis khusus, jadi wajib persis. Nama golongan tidak dirujuk.
- Urutan pool menentukan isi dan basis alokasinya; nama pool boleh lain.
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, bulan lepas, dan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol); semuanya tidak nol pada masukan ini: jumlah permintaan per jenis, kapasitas per jenis, kursi per rombongan, tahun studi, hari jual per jenis, stok lalu + pembelian per bahan (K-27), serta jumlah jam alat dan jumlah unit terisi (K-29a, K-32). Bila jumlah basis suatu pool nol, nilai pool itu (variabel + tetap terserap) menjadi beban kapasitas menganggur; tidak terjadi di sini.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan); semuanya tidak nol pada masukan ini: okupansi normal (0,9), jumlah jam orang kedua jenis (K-33), hari kalender, umur aset, masa sewa, dan masa uang pangkal pada bulan ada penerimaan. Tarif kursi per golongan juga pembagi tanpa penjaga untuk pos memo bagian SPP (O.1).

Golongan `siswa beasiswa` tidak punya siswa baru di Maret (pendaftar 0): uang pangkal diterima nol, tetapi cicilan penerimaan Januari dan Februari tetap diperhitungkan (K-18).
