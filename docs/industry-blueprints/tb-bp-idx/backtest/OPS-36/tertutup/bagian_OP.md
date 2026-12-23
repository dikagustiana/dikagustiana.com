## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` adalah unit barang (K-01).

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E1.VOL_JUAL_BP | Volume jual per produk × kanal (K-10) = dipesan × pemenuhan dari stok × (1 − porsi ditahan) × (1 + skenario volume); **sebelum** retur; komponen × proyek special bid nol. |
| L2.E1.PDPT_KOTOR | Volume jual × harga daftar × (1 + skenario harga) (K-10); **sebelum** potongan, promo, dan retur, tanpa PPN. |
| L2.E1.DISKON | Potongan = pendapatan kotor × diskon pelanggan (K-11); **tidak** termasuk promo dan rafaksi dan retur. |
| L2.E1.RETUR | Nilai retur = (kotor − potongan − promo) × persen RMA (K-13); **termasuk** retur layak dan rusak; **bukan** nilai biaya barang retur. |
| L2.E1.PDPT_NETO | Kotor − potongan − promo − retur per produk × kanal (K-14); **tidak** dikurangi biaya saluran dan garansi, tanpa PPN. |
| L2.E1.BIAYA_SALURAN | Komisi saluran per kanal = pendapatan neto kanal × persen komisi saluran (K-15); **bukan** komisi lapis umum (nol), bukan listing, dan bukan garansi. |
| L2.E1.TRIP | Trip armada sendiri per kanal (K-15a) = yang lebih besar dari hitungan titik antar dan hitungan muatan, keduanya × porsi armada sendiri; pecahan, tidak dibulatkan; **tidak** termasuk angkutan pihak ketiga. |
| L2.E1.BIAYA_KIRIM | Biaya pengiriman per kanal (K-15a) = BBM + perawatan + tol + jasa angkut pihak ketiga; **tidak** termasuk gaji sopir dan awak, biaya saluran, dan beban garansi. |
| L2.E1.BEBAN_GARANSI | Beban garansi per produk (K-15c) = pendapatan neto produk atas semua kanal × persen garansi; **bukan** dari pendapatan kotor dan **tidak** termasuk klaim barang rusak dari retur. |
| L2.E1.UNIT_AKTIVITAS | Unit ditangani per produk × aktivitas (K-21) = unit dibeli × bobot masuk + unit terjual × bobot keluar + unit retur × bobot retur; arus masuk memakai unit **dibeli**, bukan unit layak. |
| L2.E1.JAM_ORANG | Jam orang per aktivitas (K-22) = jumlah atas produk dari unit ditangani × jam orang per unit; untuk `muat dan kirim` jam per unit = jam awak per unit ditangani K-15b, sehingga jumlahnya = Σ(trip × jam awak per trip); **tidak** termasuk jam alat. |
| L2.E1.UTILISASI | Utilisasi per aktivitas (K-22) = yang terbesar dari rasio jam alat, rasio unit ditangani terhadap kapasitas, dan rasio jam orang; **tidak** dibatasi 1 dan **tidak** memuat utilisasi ruang. |
| L2.E1.STOK_TARGET | Target stok akhir per produk (K-25) = unit terjual bulan **berikut** × hari (tunggu + siklus + pengaman dasar + tambahan) ÷ hari kalender bulan itu; Maret memakai penjualan Maret. |
| L2.E1.BELI_UNIT | Unit dibeli per produk (K-25) = kebutuhan unit layak ÷ (1 − selisih terima); **termasuk** unit yang diklaim saat terima, tidak dibulatkan. |
| L2.E1.STOK_UNIT | Stok akhir unit per produk (K-25) = stok lalu + unit layak − terjual + retur layak − susut − dihapus; **tidak** termasuk retur rusak. |
| L2.E1.HARGA_BELI | Harga perolehan per unit (K-26) = harga USD × kurs **bulan itu** × (1 + bea) × (1 + skenario bahan) + angkut impor; **bukan** kurs acuan PO dan **tidak** dikurangi rabat. |
| L2.E1.BELI_RP | Nilai pembelian per produk (K-26) = unit dibeli × harga perolehan; **tidak** dikurangi rabat, klaim saat terima, dan kompensasi. |
| L2.E1.RABAT_BELI_RP | Rabat pembelian per produk (K-27) = nilai pembelian × Σ(porsi prinsipal × pencapaian target × tarif rebate); **tidak** termasuk MDF dan backend. |
| L2.E1.KLAIM_TERIMA_RP | Klaim saat terima per produk (K-27) = unit dibeli × selisih terima × harga perolehan di luar biaya proses sendiri (nol di paket ini); **tidak** termasuk klaim barang rusak dari retur. |
| L2.E1.PP_RP | Kompensasi penurunan harga per produk (K-27) = stok unit akhir **bulan lalu** × selisih harga prinsipal × porsi berhak; **bukan** dari stok akhir bulan itu. |
| L2.E1.HPP_UNIT | Biaya rata-rata per unit (K-28) = (saldo lalu + pembelian − klaim saat terima − rabat − kompensasi) ÷ (stok lalu + unit layak); **tidak** termasuk biaya gudang dan layan. |
| L2.E1.HPP_BARANG | Beban pokok barang terjual per produk (K-28) = (unit terjual − unit retur seluruhnya) × biaya rata-rata; **tidak** termasuk retur rusak, susut, penghapusan, insentif, dan biaya layan. |
| L2.E1.SALDO_DAGANG | Saldo persediaan Rp akhir per produk (K-28), **sebelum** penyisihan. |
| L2.E1.PENYISIHAN_SALDO | Saldo penyisihan per produk (K-28a) = saldo persediaan × porsi umur lama × persen NRV; **saldo**, bukan beban bulan itu. |
| L2.E1.INSENTIF_RP | Insentif prinsipal per produk (K-28b) = unit terjual semua kanal × MDF per unit + unit terjual kanal `proyek special bid` saja × backend special bid per unit, keduanya **sebelum** retur; **tidak** termasuk backend atas unit reseller dan system integrator, dan **tidak** termasuk rabat pembelian. |
| L2.E1.KLAIM_BARANG | Klaim barang rusak per produk (K-28b) = beban barang rusak dari retur × porsi dapat diklaim; **tidak** termasuk klaim saat terima. |
| L2.E1.KLAIM_TERHITUNG | Klaim dan rabat terhitung per prinsipal (K-28c) = bagian porsi dari (klaim saat terima + klaim barang rusak + insentif + kompensasi) + pembelian berporsi × rabat prinsipal itu; **sebelum** klaim ditolak. |
| L2.E1.PIUTANG_PRINSIPAL | Saldo piutang klaim per prinsipal (K-28c) = (klaim terhitung − klaim ditolak) × hari tagih ÷ hari kalender; **saldo**, tidak termasuk uang muka prinsipal. |
| L2.E1.SALDO_PEMBIAYAAN | Saldo utang pembiayaan persediaan (K-28d) = Σ saldo persediaan **sebelum** penyisihan × porsi dibiayai; **tidak** termasuk bunga. |
| L2.E1.UPAH_VARIABEL | Upah harian dan borongan (K-52) = (jam orang `ambil dan kemas` dan `retur` × tarif jam + unit ditangani `terima` × tarif borongan) × indeks upah; **tidak** termasuk jam awak `muat dan kirim` (basis BULANAN), gaji bulanan LANGSUNG, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E1.OVH_GERAK | Bagian mengikuti kegiatan ketiga pool per produk (K-29a) menurut porsi jam alat produk; **tanpa** faktor serap dan **tidak** termasuk alokasi bagian dasar. |
| L2.E1.FAKTOR_SERAP | Faktor serap (K-31) = min(1; max(utilisasi penentu, utilisasi ruang) ÷ kapasitas normal). |
| L2.E1.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap pool dasar yang tidak terserap (+ pool tanpa basis); **tidak** termasuk bagian mengikuti kegiatan. |
| L2.E1.OVH_PRODUK | Biaya gudang per produk (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah layan langsung dan beban menganggur. |
| L2.E1.UPAH_PRODUK | Upah layan langsung per produk (K-33) = seluruh biaya SDM LANGSUNG × porsi jam orang produk (termasuk jam awak); **termasuk** upah harian dan borongan, THR, bonus, BPJS. |
| L3.OPS36.PEMENUHAN_GABUNG | Tingkat pemenuhan per produk × kanal (K-10) = pemenuhan dari stok × (1 − porsi pesanan ditahan kanal); **tidak** termasuk skenario volume. |
| L3.OPS36.PENCAPAIAN_TARGET | Pencapaian target sell-in per prinsipal (K-27) = Σ produk (unit **dibeli** × porsi prinsipal) ÷ target sell-in; **bukan** unit terjual dan **bukan** unit layak; tanpa batas atas. |
| L3.OPS36.REBATE_RATE | Persen rabat per prinsipal (K-27) = pencapaian target × tarif rebate; **tidak** dibatasi tarif dan tanpa ambang. |
| L3.OPS36.KIRIM_PER_UNIT | Biaya kirim per unit per kanal (K-15a) = (biaya pengiriman kanal ÷ titik antar) ÷ ukuran drop, yaitu biaya pengiriman kanal ÷ unit terkirim kanal (nol bila titik antar atau ukuran drop nol); **termasuk** jasa angkut pihak ketiga, **tidak** termasuk biaya saluran, garansi, dan gaji awak. |
| L3.OPS36.JAM_AWAK_UNIT | Jam awak per unit ditangani muat dan kirim (K-15b) = Σ(trip × jam per trip) ÷ Σ unit ditangani aktivitas `muat dan kirim` semua produk (K-21, sudah berbobot), **bukan** ÷ unit terkirim; satu angka untuk semua produk; **tidak** termasuk jam orang aktivitas lain. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya gudang dan upah layan dicatat di akun SDM, penyusutan, dan pool; biaya layan yang dibebankan ke beban pokok laporan tidak punya akun sendiri, dan akun HPP hanya memuat barang. Rabat, klaim saat terima, dan kompensasi tidak punya akun laba rugi (masuk akun persediaan). **Hubungan kontrol TB:** jumlah semua akun neraca nol; jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE satu-satunya akun yang mencatat ulang biaya tanpa akun lawan, karena biaya kapasitas menganggur sudah ada di akun SDM, penyusutan, dan pool. Paket ini satu engine; semua akun engine diisi E1 saja, tanpa eliminasi.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJ_DAGANG | pendapatan kotor semua produk dan kanal (K-10); kredit |
| POTONGAN, PROMO_RAFAKSI, RETUR | K-11, K-12, K-13; debit |
| BIAYA_SALURAN | K-15 |
| KIRIM_BBM, KIRIM_PERAWATAN, KIRIM_TOL, KIRIM_JASA | butir 4, 5, 6, 7 K-15a, jumlah kanal |
| BEBAN_GARANSI | beban garansi semua produk (K-15c); debit |
| JUAL_KHUSUS | nol |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | pool 7 sampai 10 |
| IDLE | beban kapasitas menganggur (K-31); hanya Maret |
| HPP | beban pokok barang terjual semua produk (K-28), tanpa biaya layan |
| RUSAK_RETUR, SUSUT_SELISIH, AFKIR | K-28 (AFKIR hanya komponen) |
| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-28a), jumlah kumulatif; di masukan ini kredit di ketiga bulan |
| BEBAN_KLAIM_TOLAK | klaim ditolak semua prinsipal (K-28c); debit |
| PENGURANG_PRINSIPAL | − (insentif + klaim barang rusak) semua produk (K-28b); kredit |
| BEBAN_BUNGA_STOK | bunga pembiayaan persediaan (K-28d) |
| VARIANS_GUDANG, PDPT_JASA, HPP_JASA | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51 sampai K-55) |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG (K-52) |
| IMBALAN | K-57 |
| KIRIM, KOMISI | nol (K-40, K-41) |
| PROMOSI, LISTING | K-42, K-43 |
| CKPN_BEBAN | beban kerugian piutang K-90 (bisa kredit) |
| GA_SEWA_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI | beban umum tunai yang diisi (K-45); sembilan akun GA lain nol |
| JASA_MANAJEMEN | nol |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | K-70, K-71, K-64 |
| PDPT_BUNGA, LAIN_LAIN | input bulanan; kredit |
| LABA_JUAL_ASET | laba pelepasan (K-63); kredit bila laba |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol (selisih kurs pembelian ada di harga perolehan, K-26) |
| PPN_MASUK, PPH25 | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit); PIUTANG_PRINSIPAL dan UM_PRINSIPAL dari K-28c; UTANG_PEMBIAYAAN dari K-28d; UM_JUAL = jumlah uang muka pelanggan; UM_BELI = uang muka pemasok |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** titik pesan ulang, hari stok, harga neto dan margin per unit, biaya kirim per unit, muatan per trip, penjualan hilang karena pemenuhan, komitmen pembelian terbuka, bagian variabel beban pokok, upah dan overhead variabel per produk, biaya layan per unit, kontribusi per unit, semua cek kapasitas (unit, jam alat, jam orang, ruang), cek pemenuhan, cek muatan, cek mutasi persediaan, cek klaim, dan cek alokasi.

**Memo lapis khusus** (dihitung, tidak masuk laporan; semuanya per bulan):
- Penjualan rata-rata per hari per produk = unit terjual (K-10) ÷ hari kalender. Hari stok per produk = stok akhir unit ÷ penjualan rata-rata per hari (nol bila penjualan nol). Usulan unit beli = unit dibeli (K-25). Titik pesan ulang per produk = unit terjual × (hari tunggu + hari pengaman dasar + hari tambahan) ÷ hari kalender (tanpa hari siklus). Hari pengaman total = dasar + tambahan (K-25).
- Nilai bersih mengejar target per produk = harga perolehan (K-26) × Σ(porsi prinsipal × persen rabat prinsipal) − biaya rata-rata (K-28) × (bunga pembiayaan setahun ÷ 12 × hari stok tambahan ÷ hari kalender + persen penghapusan).
- Komitmen pembelian terbuka = Σ produk (nilai pembelian × hari tunggu) ÷ hari kalender.
- Harga PO rupiah per produk = harga USD × kurs acuan PO; landed PO = harga PO rupiah × (1 + bea) + angkut impor; selisih kurs bayar per unit = harga USD × (kurs bulan itu − kurs acuan PO) (Februari server dan penyimpanan 7.000 × 250 = 1,75 juta per unit). Ketiganya memo; harga perolehan yang dipakai adalah K-26. Landed cost per unit = harga perolehan K-26 (biaya masuk lain nol).
- Persen selisih terima, unit diklaim saat terima, rabat per unit dibeli (= rabat ÷ unit dibeli) dan harga beli neto (= harga perolehan − rabat per unit), nilai unit masuk (= unit layak × harga perolehan), nilai stok lama (= saldo persediaan × porsi umur lama), susut dan rusak per unit terjual, nilai susut + rusak + penghapusan, kerugian rusak setelah klaim, penyisihan total, persediaan total, beban pokok barang total, biaya rata-rata per unit (= K-28).
- Insentif per unit (= MDF + backend × unit terjual kanal `proyek special bid` ÷ unit terjual semua kanal, K-28b), kompensasi per unit (= selisih harga × porsi berhak), pencapaian target dan persen rabat per prinsipal (K-27), klaim ditolak per prinsipal (= K-28c).
- Kebocoran per unit per produk = (beban susut + beban rusak retur + penghapusan + **perubahan** saldo penyisihan bulan itu + Σ prinsipal klaim ditolak × porsi pembelian + beban garansi) ÷ unit terjual (nol bila penjualan nol). Perubahan saldo penyisihan = saldo penyisihan produk itu akhir bulan itu − akhir bulan lalu (K-28a; Januari terhadap saldo awal), boleh negatif; bukan saldonya.
- Harga jual neto per unit per produk = Σ kanal pendapatan neto ÷ unit terjual; margin kotor per unit = harga jual neto − biaya rata-rata (K-28). Volume jual per produk = unit terjual.
- Porsi pendapatan per kanal = pendapatan neto kanal ÷ pendapatan neto semua kanal; penjualan tertunda karena pesanan tertahan = Σ kanal [Σ produk (unit dipesan × harga jual K-10) × porsi pesanan ditahan kanal]; fill rate per produk = unit terjual ÷ Σ kanal unit dipesan.
- Drop size per kanal = ukuran drop (K-15a); utilisasi muatan = muatan per trip ÷ kapasitas muat; biaya kirim per drop = biaya pengiriman kanal ÷ titik antar; biaya pengiriman total; volume terealisasi per kanal = unit terkirim kanal; beban kirim dan garansi = biaya pengiriman total + beban garansi total.
- Pendapatan neto total, piutang usaha total (= Σ saldo piutang kanal K-90, sebelum cadangan), utang usaha prinsipal (= saldo utang usaha K-91), piutang rabat (= Σ piutang prinsipal), nilai klaim per prinsipal (= klaim terhitung), klaim terbuka per prinsipal (= piutang prinsipal), pendapatan dari prinsipal per unit (= (rabat + insentif) ÷ unit terjual).
- Siklus kas per kanal = hari stok rata-rata tertimbang unit terjual [Σ produk (stok akhir unit ÷ unit terjual × hari kalender × unit terjual) ÷ Σ unit terjual] + hari piutang kanal − hari utang bahan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek lapis khusus tidak dijaga status bulan, jadi nilainya tidak nol di bulan BP; abaikan): stok opname, rabat dan klaim diterima, nilai faktur prinsipal, sell-out menurut nomor seri, beban pokok menurut kartu seri, saldo persediaan menurut buku besar, tujuh pembanding biaya gudang di K-36.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS36.STOK_OPNAME, L3.OPS36.RABAT_DITERIMA, L3.OPS36.NILAI_FAKTUR_PRINSIPAL, L3.OPS36.SELL_OUT_SERI, L3.OPS36.HPP_KOTOR_SERI, L2.E1.STOK_AKTUAL_GL.
Input memo: L3.OPS36.KURS_ACUAN_PO (lihat K-26).

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E1` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| produk `p` | E1 | `laptop dan desktop`, `server dan penyimpanan`, `komponen`, `perangkat jaringan` | K-10; satuan unit |
| kanal `c` | E1 | `reseller`, `proyek special bid`, `system integrator` | K-10, K-15a; backend special bid (K-28b) hanya atas anggota bernama persis `proyek special bid`; komponen tidak dijual ke `proyek special bid` (unit dipesan kosong) |
| prinsipal `r` | E1 | `prinsipal perangkat`, `prinsipal jaringan` | K-27, K-28c |
| aktivitas `s` | E1 | `terima`, `simpan`, `ambil dan kemas`, `muat dan kirim`, `retur`; atribut `L2.E1.BASIS_UPAH` = `BORONG`, `BULANAN`, `JAM`, `BULANAN`, `JAM` | K-20 sampai K-22, K-52; jam awak K-15b masuk ke anggota bernama persis `muat dan kirim` |
| lini jasa `v` | E1 | tidak ada anggota (`anggota.csv` tidak memuat dimensi `v`) | K-17; seluruh blok jasa kosong |
| pool `g` | E1 | `SDM tidak langsung`, `staf gudang dan toko`, `penyusutan`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi persediaan` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `rak dan alat angkut gudang` (`PABRIK`), `rak gudang tambahan` (`PABRIK`; belanja Jan dan Feb, siap Feb), `kendaraan operasional lama` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kantor cabang penjualan`, atribut `L1.12.TUJUAN_SEWA=JUAL` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.AKTIVITAS, L2.E1.LAYANAN, L2.E1.POOL (lewat `anggota.csv` lingkup E1); L3.OPS36.PRODUK, L3.OPS36.KANAL, L3.OPS36.PRINSIPAL, L3.OPS36.AKTIVITAS (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Dua nama anggota engine dirujuk lapis khusus secara langsung dan harus tertulis persis: aktivitas `muat dan kirim` (K-15b) dan kanal `proyek special bid` (backend special bid, K-28b). Selain itu yang wajib persis adalah nilai atribut basis upah (`JAM`, `BORONG`, `BULANAN`), nama kelompok `k`, tujuan `u`, dan jenis fasilitas.
- Urutan pool menentukan basis alokasi (K-29).
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini **tidak ada** pembagi dijaga yang bernilai nol di pos laporan. Daftarnya: ukuran drop, titik antar per rute, dan kapasitas muat (K-15a), jumlah unit ditangani `muat dan kirim` (jam awak, K-15b), unit terjual tiap produk (insentif per unit, K-28b), target sell-in tiap prinsipal (K-27), jam tersedia, kapasitas unit, dan jam orang tersedia tiap aktivitas (K-22; jam alat aktivitas `retur` nol tetapi itu pembilang), kapasitas ruang (K-23), jumlah jam alat (K-29a), jumlah basis tiap pool (K-32), dan stok lalu + unit layak tiap produk (K-28); untuk memo: unit terjual, unit dibeli, titik antar, unit dipesan, dan pendapatan neto total. Pasangan komponen × proyek special bid bernilai nol di semua pos per pasangan (volume, pendapatan, retur), tanpa pembagi nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol: faktor terima tiap produk (K-25); kapasitas normal (K-31); jumlah jam orang semua produk (K-33); hari kalender; umur aset dan masa sewa (K-62, K-64).
