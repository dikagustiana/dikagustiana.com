## D. Persediaan dan biaya langsung

### D.1 Engine ritel (E1): pembelian dan persediaan barang dagang

**K-214 Susut dan penghapusan (unit).** Unit susut = stok unit **akhir bulan lalu** × persen susut dan selisih opname. Unit dihapus = stok unit akhir bulan lalu × persen penghapusan.
Input: {1:SUSUT_PCT,HAPUS_PCT}.

**K-215 Rencana pembelian dan stok unit.** Per produk, berurutan:
1. Target stok akhir = unit terjual produk **bulan berikut** (K-03) × (hari waktu tunggu + hari siklus pesan + hari pengaman) ÷ hari kalender **bulan itu**.
2. Kebutuhan unit layak = unit terjual − unit retur layak (K-203) + unit dihapus + unit susut + target stok akhir − stok akhir bulan lalu, **minimal nol**.
3. Faktor terima = 1 − persen kurang atau rusak saat terima.
4. Unit dibeli = kebutuhan unit layak ÷ faktor terima. Tidak dibulatkan.
5. Unit layak masuk stok = unit dibeli × faktor terima. Unit diklaim saat terima = unit dibeli × persen kurang atau rusak saat terima.
6. Stok akhir = stok bulan lalu + unit layak masuk stok − unit terjual + unit retur layak − unit susut − unit dihapus.

Input: {1:LEAD_TIME,SIKLUS_PESAN,PENGAMAN,SELISIH_TERIMA_PCT}.
Saldo awal: L2.E1.STOK_UNIT per produk.

**K-216 Harga perolehan dan nilai pembelian.** Per produk:
- Harga perolehan per unit dibeli = [harga beli rupiah + harga beli USD × kurs bulan itu × (1 + persen bea masuk)] × (1 + skenario bahan) + ongkos angkut masuk + biaya penanganan masuk. Tidak ada suku yang diindeks inflasi, dan skenario bahan tidak mengenai ongkos masuk dan penanganan.
- Nilai pembelian = unit **dibeli** (bukan unit layak) × harga perolehan per unit.

`barang konsumen cepat laku` dan `fashion dan perlengkapan` dibeli dalam rupiah, `elektronik dan rumah tangga` dalam USD. Nilai pembelian **bruto** ini (sebelum rabat, klaim, dan kompensasi) dipakai PPN masukan (K-81) dan utang usaha (K-91).
Input: {1:HARGA_LOKAL,HARGA_USD,BEA_PCT,ONGKOS_MASUK,BIAYA_MASUK_UNIT}, L1.1.KURS.

**K-217 Pengurang nilai persediaan dari pemasok.** Per produk, bulan itu juga:
- Rabat pembelian = nilai pembelian × jumlah atas pemasok dari (porsi pembelian dari pemasok × persen rabat pemasok).
- Klaim saat terima = unit diklaim saat terima (K-215) × harga perolehan per unit **tanpa** biaya proses sendiri. Biaya proses tidak ditagihkan ke pemasok; di masukan ini biaya proses kosong (K-208), jadi harganya sama dengan harga perolehan K-216.
- Kompensasi penurunan harga = stok unit **akhir bulan lalu** × kompensasi per unit stok. Di masukan hanya elektronik di Maret.

Input: {1:PORSI_PRINSIPAL,RABAT_BELI_PCT,PP_UNIT}.

**K-218 Persediaan: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo Rp akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi penurunan harga) ÷ (stok unit akhir bulan lalu + unit layak masuk stok).
- Beban pokok barang terjual = (unit terjual − unit retur, **seluruh** retur) × biaya rata-rata.
- Beban barang rusak dari retur = unit retur rusak × biaya rata-rata.
- Beban susut = unit susut × biaya rata-rata. Penghapusan persediaan = unit dihapus × biaya rata-rata.
- Saldo akhir Rp = saldo bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi − beban pokok barang terjual − beban barang rusak − beban susut − penghapusan.

Biaya gudang (K-230 sampai K-235) **tidak** dikapitalisasi ke persediaan.
Saldo awal: L2.E1.SALDO_DAGANG dan L2.E1.STOK_UNIT per produk.

**K-219 Penyisihan penurunan nilai persediaan.** Saldo penyisihan per produk = saldo persediaan Rp akhir bulan itu (K-218) × porsi nilai stok usang × persen selisih biaya terhadap nilai realisasi bersih. Beban penurunan nilai = jumlah saldo penyisihan akhir bulan itu − jumlah saldo akhir bulan lalu (negatif = pemulihan, terjadi di Januari dan Maret). Beban ini masuk beban pokok (K-237) dan nonkas.
Input: {1:USANG_PCT,NRV_POTONG_PCT}.
Saldo awal: L2.E1.PENYISIHAN_SALDO per produk.

**K-220 Insentif pemasok dan klaim barang rusak.** Per produk:
- Insentif = unit terjual (sebelum retur) × insentif per unit. Tidak diindeks.
- Klaim barang rusak = beban barang rusak dari retur (K-218) × porsi yang dapat diklaim.

Keduanya mengurangi beban pokok (K-237), bukan persediaan.
Input: {1:INSENTIF_UNIT,KLAIM_RUSAK_PCT}.

**K-221 Klaim per pemasok, klaim ditolak, piutang pemasok, dan uang muka.** Per pemasok `r`:
- Klaim dan rabat terhitung = jumlah atas produk dari [(klaim saat terima + klaim barang rusak + insentif + kompensasi penurunan harga) × porsi pembelian produk dari pemasok itu] + [jumlah atas produk dari (nilai pembelian × porsi pembelian dari pemasok itu)] × persen rabat pemasok itu.
- Klaim ditolak = klaim terhitung × persen ditolak. Jumlahnya **menambah** beban pokok (K-237).
- Saldo piutang klaim dan rabat = (klaim terhitung − klaim ditolak) bulan itu × hari tagih ÷ hari kalender. Tanpa PPN; sisanya dianggap diterima tunai bulan itu.
- Uang muka kepada pemasok diisi sebagai **saldo akhir bulan**.

Piutang klaim dan uang muka pemasok adalah aset operasi lain engine (K-95).
Input: {1:TOLAK_PCT,HARI_TAGIH_KLAIM,UM_PRINSIPAL}.
Saldo awal: L2.E1.PIUTANG_PRINSIPAL dan L2.E1.UM_PRINSIPAL per pemasok.

**K-222 Pembiayaan persediaan.** Saldo utang pembiayaan = jumlah atas produk dari (saldo persediaan Rp akhir bulan itu, **sebelum** penyisihan × porsi dibiayai). Bunga bulan itu = saldo pembiayaan **akhir bulan lalu** × suku bunga tahunan ÷ 12, dibayar tunai. Saldo pembiayaan adalah liabilitas operasi lain engine (K-96), jadi perubahannya di arus kas operasi; bunganya masuk beban keuangan (K-100), bukan beban pokok.
Input: {1:PORSI_DIBIAYAI,BUNGA_STOK_PCT}.
Saldo awal: L2.E1.SALDO_PEMBIAYAAN.

### D.2 Engine marketplace (E12): blok kuota dan biaya langsung

**K-28 Unit blok kuota.** Per kanal, berurutan:
1. Unit dipakai = unit terjual prinsipal (K-11) × (1 − tingkat pembatalan). Di kanal iklan: satuan tayang yang benar-benar ditayangkan. Di kanal AGEN nol.
2. Unit hangus = stok bulan lalu × porsi hangus.
3. Target stok = unit dipakai bulan berikut × hari stok ÷ hari kalender.
4. Pembelian unit = unit dipakai + unit hangus + target − stok bulan lalu, minimal nol.
5. Stok akhir = stok bulan lalu + pembelian − unit dipakai − unit hangus.

Porsi hangus, hari stok, dan stok pembuka nol di masukan ini, jadi pembelian unit = unit dipakai dan stok selalu nol. Yang berpengaruh ke laporan hanya butir 1 (K-29).
Input (kosong): {2:HANGUS_PCT,HARI_STOK_BLOK}.
Saldo awal: L2.E12.STOK_UNIT (nol).

**K-28a Nilai blok dan deposit (bernilai nol).** Nilai pembelian blok = pembelian unit × harga beli blok. Harga belinya kosong, jadi nilai pembelian, harga rata-rata, beban pokok blok, kerugian blok hangus, saldo persediaan blok, dan deposit kepada pemasok semuanya nol. Biaya penayangan iklan dihitung lewat K-29, bukan di sini.
Input (kosong): {2:HARGA_BELI,PORSI_DEPOSIT,DEPOSIT_BAYAR}.
Saldo awal: L2.E12.SALDO_BLOK, L2.E12.DEPOSIT (nol).

**K-29 Biaya penayangan iklan dan biaya pihak ketiga.** Per kanal:
- Biaya penayangan iklan = (jumlah biaya per satuan tayang atas kedua komponen `m`) × unit dipakai (K-28 butir 1, jadi **sesudah** pembatalan 1%) × indeks inflasi × (1 + skenario bahan). Nol di kanal AGEN.
- Biaya pihak ketiga = unit terjual (K-11, sebelum pembatalan) × biaya per unit × indeks inflasi. Di masukan hanya `marketplace elektronik dan rumah tangga`.

Keduanya masuk beban pokok (K-37), dasar PPN masukan engine, dan dasar utang biaya langsung (K-29c).
Input: {2:BIAYA_UNIT,PIHAK3_UNIT}.

**K-29a Biaya pembayaran, kompensasi, selisih tarif, dan kerugian penipuan.** Per kanal, tidak diindeks:
- Biaya gerbang pembayaran = penerimaan tunai dari pelanggan (K-20) × persen biaya kartu.
- Kompensasi keluhan = NTB × persen kompensasi.
- Selisih tarif pemasok = NTB agen × persen selisih (kosong).
- Kerugian penipuan dan tolak bayar = NTB × persen kerugian.

Keempatnya masuk beban pokok (K-37) dan dibayar tunai bulan itu: tanpa PPN masukan, utang, dan akrual.
Input: {2:KARTU_PCT,KOMP_PCT,SELISIH_PCT,FRAUD_PCT}.

**K-29b Kasbon operasional (tidak hidup).** Saldo = biaya penayangan × hari kasbon ÷ hari kalender; hari kasbon kosong, jadi nol.
Input (kosong): {2:HARI_KASBON}.
Saldo awal: L2.E12.UM_PEMANDU (nol).

**K-29c Utang biaya langsung dan dasar PPN masukan E12.**
- Saldo utang biaya langsung per kanal = (biaya penayangan + biaya pihak ketiga) bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang biaya ÷ hari kalender. Dihitung ulang tiap bulan dan termasuk PPN. Liabilitas operasi lain engine (K-96).
- Dasar PPN masukan E12 = jumlah atas kanal dari (biaya penayangan + biaya pihak ketiga) (K-81).

Biaya ini tidak masuk utang usaha (K-91), utang lain-lain (K-92), atau akrual (K-66).
Input: {2:HARI_UTANG_BIAYA}, L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.
Saldo awal: L2.E12.UTANG_BIAYA per kanal.

---

## E. Upah langsung, pool biaya, dan beban pokok

### E.1 Engine ritel (E1)

**K-230 Upah layan langsung per produk.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58: gaji bulanan, upah harian dan borongan kedua engine, THR, bonus, BPJS) × porsi biaya bersama E1 (K-241), dialokasikan ke produk menurut porsi jam orang produk (K-212) terhadap jumlah jam orang ketiga produk. Tidak terkena faktor serap.
Input: {1:PORSI_BERSAMA}.

**K-231 Pool biaya gudang E1.** Sepuluh pool. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti gudang pemenuhan, armada, dan sarana platform.

| No | Pool | Isi | Sifat | Basis alokasi ke produk |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM TIDAK_LANGSUNG × porsi biaya bersama E1 | SEMI | jam orang |
| 2 | Gaji staf gudang | Biaya SDM STAF_PABRIK × porsi biaya bersama E1 | TETAP | jam orang |
| 3 | Penyusutan | (Penyusutan aset tetap + aset hak guna bertujuan PABRIK) × porsi biaya bersama E1 | TETAP | jam alat |
| 4 | Listrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat |
| 6 | Pemeliharaan alat angkut dan rak | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Keamanan dan kebersihan | Dasar × indeks inflasi | TETAP | luas per produk |
| 9 | Pengendalian mutu, kedaluwarsa, dan opname | Dasar × indeks inflasi | TETAP | unit terjual per produk |
| 10 | Asuransi persediaan dan gudang | Dasar × indeks inflasi | TETAP | luas per produk |

Pool 4 sampai 10 (bagian dasar ditambah bagian mengikuti kegiatan, K-232) adalah **pool tunai E1**: jumlahnya masuk akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92). Pool tunai E1 seluruhnya milik E1 dan tidak dikalikan porsi biaya bersama.
Input: {1:POOL_LISTRIK_DASAR,POOL_AIR_DASAR,POOL_PEML_ALAT_DASAR,POOL_PEML_BANG_DASAR,POOL_KEAMANAN_DASAR,POOL_MUTU_DASAR,POOL_ASURANSI_STOK_DASAR,LUAS_PRODUK}.

**K-232 Bagian pool E1 yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per **jam alat**, pada harga Desember 2026. Bagian mengikuti kegiatan tiap pool = tarif × jumlah jam alat ketiga produk (K-212) × indeks inflasi; untuk listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan, dan jumlah inilah yang dibayar.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-233), faktor serap (K-234), dan alokasi (K-235).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam alat, tanpa faktor serap.

Input: {1:POOL_LISTRIK_TARIF,POOL_AIR_TARIF,POOL_PEML_ALAT_TARIF}.

**K-233 Pemisahan variabel dan tetap E1.** Bagian variabel pool = nilai pool (pool 4 sampai 6: bagian dasar saja) × porsi variabel. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: {1:POOL_VAR_PCT}.

**K-234 Faktor serap dan beban kapasitas menganggur E1.** Utilisasi acuan = **yang lebih tinggi** antara utilisasi penentu (K-212) dan utilisasi ruang simpan (K-213). Faktor serap = yang lebih kecil antara 1 dan (utilisasi acuan ÷ utilisasi kapasitas normal). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap menjadi beban kapasitas menganggur E1 di beban pokok bulan itu. Di masukan ini hanya Februari yang di bawah normal.
Input: {1:KAP_NORMAL}.

**K-235 Alokasi pool E1 ke produk.**
1. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk (tabel K-231). Bila jumlah basis suatu pool nol, bagian itu ditambahkan ke beban kapasitas menganggur.
2. Tambahkan bagian mengikuti kegiatan per produk (K-232). Hasilnya **biaya gudang per produk**.
3. Biaya gudang dan layan per produk = upah layan langsung (K-230) + biaya gudang per produk.

Tidak ada alokasi bertahap antarpool. Seluruh biaya gudang dan layan menjadi beban pokok **bulan itu**. Kontrol: jumlah biaya gudang ketiga produk + beban kapasitas menganggur = jumlah nilai sepuluh pool (bagian dasar) + bagian mengikuti kegiatan.

**K-236 Varians biaya gudang E1.** Pada bulan BP varians nol.
Input (pembanding aktual, kosong): L2.E1.GL_LISTRIK, L2.E1.GL_AIR, L2.E1.GL_PEML_ALAT, L2.E1.GL_PEML_BANG, L2.E1.GL_KEAMANAN, L2.E1.GL_MUTU, L2.E1.GL_ASURANSI_STOK.

**K-237 Beban pokok E1.** Jumlah atas produk dari beban pokok barang terjual (K-218)
- \+ biaya gudang dan layan ketiga produk (K-235)
- \+ beban kapasitas menganggur E1 (K-234)
- \+ beban barang rusak dari retur + beban susut + penghapusan persediaan (K-218)
- \+ beban (pemulihan) penurunan nilai persediaan (K-219)
- \+ klaim dan rabat ditolak kedua pemasok (K-221)
- − insentif pemasok − klaim barang rusak (K-220)
- \+ beban pokok jasa pemenuhan (K-205) + varians (nol).

Rabat pembelian, klaim saat terima, dan kompensasi penurunan harga tidak muncul sendiri; pengaruhnya lewat biaya rata-rata. Biaya pengiriman, saluran, garansi, dan beban khusus ada di beban penjualan. Beban pokok di laporan dibentuk di K-243.

### E.2 Engine marketplace (E12)

**K-30 Jam layanan, kapasitas, dan utilisasi E12.**
- Jam layanan per kanal = unit terjual (K-11) × jam layanan per unit.
- Jam tersedia = (jumlah orang kelompok LANGSUNG (K-50) × porsi biaya bersama E12 + tenaga lepas harian E12) × jam kerja per orang per hari × hari kerja (K-05).
- Utilisasi layanan = jumlah jam layanan ketiga kanal ÷ jam tersedia. Boleh di atas 1.

Input: {2:JAM_LAYANAN_UNIT,JAM_KERJA_ORANG,HC_HARIAN,PORSI_BERSAMA}.

**K-30a Shift tambahan.** Kedua engine **tidak punya** blok shift tambahan: tidak ada shift cadangan, biaya shift, atau pembulatan ke atas. Kegiatan di atas kapasitas tidak dibatasi dan tidak menimbulkan biaya.

**K-31 Upah layanan per kanal E12.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58) × porsi biaya bersama E12, dialokasikan ke kanal E12 menurut porsi jam layanan. Tidak terkena faktor serap.

**K-32 Pool biaya layanan E12.** Sembilan pool. Nama pool mengikuti anggota `g` di bagian P; beberapa nama warisan engine perantara umum ("reservasi", "usaha perjalanan") di sini berarti sarana marketplace.

| No | Pool | Isi | Sifat | Basis alokasi ke kanal |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM TIDAK_LANGSUNG × porsi biaya bersama E12 | SEMI | jam layanan |
| 2 | Gaji staf layanan | Biaya SDM STAF_PABRIK × porsi biaya bersama E12 | TETAP | jam layanan |
| 3 | Penyusutan ruang dan peralatan layanan | (Penyusutan aset tetap + aset hak guna bertujuan PABRIK) × porsi biaya bersama E12 | TETAP | luas ruang |
| 4 | Sistem reservasi dan distribusi | Bagian dasar: dasar × indeks inflasi | SEMI | unit terjual |
| 5 | Pusat layanan pelanggan | Bagian dasar: dasar × indeks inflasi | SEMI | jam layanan |
| 6 | Biaya tetap gerbang pembayaran dan bank | Dasar × indeks inflasi | TETAP | unit terjual |
| 7 | Pemeliharaan platform dan konten | Dasar × indeks inflasi | TETAP | jam sistem |
| 8 | Asuransi dan jaminan usaha perjalanan | Dasar × indeks inflasi | TETAP | unit terjual |
| 9 | Utilitas dan perawatan ruang layanan | Dasar × indeks inflasi | TETAP | luas ruang |

Jam sistem per kanal = unit terjual × jam pemrosesan sistem per unit. Pesanan dan satuan tayang dijumlah begitu saja sebagai "unit terjual". Pool 4 sampai 9 (bagian dasar ditambah bagian mengikuti kegiatan, K-32a) adalah **pool tunai E12**: masuk akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92). Tidak ada pool E12 yang terkena skenario energi.
Input: {2:POOL_SISTEM_DASAR,POOL_PUSAT_LAYANAN_DASAR,POOL_GATEWAY_DASAR,POOL_PLATFORM_DASAR,POOL_JAMINAN_DASAR,POOL_RUANG_DASAR,JAM_SISTEM_UNIT,LUAS_KANAL}.

**K-32a Bagian pool E12 yang mengikuti kegiatan (tarif pool).** Pada harga Desember 2026:
- Pool 4: tarif per unit × jumlah unit terjual ketiga kanal × indeks inflasi. Dibebankan langsung ke kanal menurut porsi unit terjual.
- Pool 5: tarif per jam × jumlah jam layanan ketiga kanal × indeks inflasi. Dibebankan langsung ke kanal menurut porsi jam layanan.

Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. **Hanya bagian dasar** yang masuk K-33 sampai K-35; bagian mengikuti kegiatan tidak terkena faktor serap.
Input: {2:POOL_SISTEM_TARIF,POOL_PUSAT_LAYANAN_TARIF}.

**K-33 Pemisahan variabel dan tetap E12.** Bagian variabel pool = nilai pool (pool 4 dan 5: bagian dasar saja) × porsi variabel. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: {2:POOL_VAR_PCT}.

**K-34 Faktor serap dan beban kapasitas menganggur E12.** Faktor serap = yang lebih kecil antara 1 dan (utilisasi layanan (K-30) ÷ utilisasi kapasitas normal E12). Bagian tetap yang tidak terserap menjadi beban kapasitas menganggur E12 di beban pokok bulan itu, tidak dibebankan ke kanal. Di masukan ini hanya Februari yang di bawah normal. Faktor serap E12 terpisah dari faktor serap E1.
Input: {2:KAP_NORMAL}.

**K-35 Alokasi pool E12 ke kanal.** Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kanal menurut porsi basis kanal (tabel K-32); bila jumlah basis nol, bagian itu ditambahkan ke beban kapasitas menganggur. Tambahkan bagian mengikuti kegiatan per kanal (K-32a). Hasilnya **overhead per kanal**. Kontrol: jumlah overhead ketiga kanal + beban kapasitas menganggur = jumlah nilai sembilan pool (bagian dasar) + bagian mengikuti kegiatan.

**K-36 Varians beban pokok E12.** Tidak ada; nol.

**K-37 Beban pokok E12.** Biaya langsung per kanal = biaya penayangan + biaya pihak ketiga (K-29) + biaya pembayaran + kompensasi + selisih tarif + kerugian penipuan (K-29a) + upah layanan (K-31) + overhead (K-35) + beban pokok dan kerugian blok (nol). Beban pokok E12 = jumlah biaya langsung ketiga kanal + beban kapasitas menganggur E12 (K-34).

### E.3 Aliran antar-engine dan lingkup

**K-240 Lingkup kanal dan dimensi.** Lapis umum memakai kelima kanal, urut seperti tabel awal bagian B, untuk piutang, cadangan kerugian, DSO, porsi kena PPN, komisi, dan listing. Angka per kanal yang dibaca lapis umum = angka E1 kanal itu + angka E12 kanal itu; engine yang tidak memiliki kanal itu menyumbang nol. Produk, aktivitas, pemasok, dan lini jasa hanya ada di E1; peran dan komponen biaya hanya ada di E12; pool `g` ada di kedua engine dengan daftar yang berbeda.

**K-241 Biaya bersama lapis umum.** Biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58), serta penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64), dibagi 0,6 ke E1 dan 0,4 ke E12.
- E1: LANGSUNG ke upah layan per produk (K-230); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan ke pool 1, 2, 3 (K-231).
- E12: LANGSUNG ke upah layanan per kanal (K-31); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan ke pool 1, 2, 3 (K-32).

Upah harian dan borongan dari kegiatan E1 dan upah tenaga lepas E12 dijumlah dahulu menjadi satu upah harian kelompok LANGSUNG (K-52), baru dibagi 0,6 dan 0,4. Jadi 40% upah borongan gudang dipikul E12, dan 60% upah tenaga lepas E12 dipikul E1.
Input: {1:PORSI_BERSAMA}, {2:PORSI_BERSAMA}.

**K-242 Penjualan internal dan eliminasi.** Sebagian iklan (12%) dibeli ritel sendiri.
- Penjualan internal = pendapatan neto kanal iklan (K-16, **sesudah** insentif penjual) × porsi penjualan internal. Kanal lain dan E1 nol.
- Lapis umum mengeliminasi angka itu sekali dari **tiga** tempat: pendapatan bersih, beban pokok penjualan, dan pembelian barang dagang yang menjadi dasar PPN masukan dan utang usaha (K-243, K-81, K-91).
- Dasar piutang dan dasar PPN keluaran kanal iklan masing-masing dikalikan (1 − porsi internal) (K-80, K-90).
- **Tidak** dieliminasi: saldo iklan prabayar (K-26), biaya penayangan (K-29), dan komisi lapis umum kanal iklan (K-41).

E1 tidak mencatat beban iklan internal di pos mana pun; beban pokok gabungan tetap dikurangi penuh sebesar penjualan internal.
Input: {2:PORSI_INTERNAL}, L2.E1.PORSI_INTERNAL (kosong).

**K-243 Penjumlahan kedua engine ke lapis umum.**
- **Pendapatan bersih** = pendapatan neto kelima kanal (K-204, K-16) + pendapatan jasa pemenuhan (K-205) − penjualan internal (K-242).
- **Beban pokok penjualan** = beban pokok E1 (K-237) + beban pokok E12 (K-37) − penjualan internal.

| Angka di lapis umum | E1 | E12 |
|---|---|---|
| Beban penjualan engine (K-44) | pengiriman + saluran + garansi + beban khusus | beban promo + beban khusus |
| Bagiannya yang tanpa PPN dan tanpa utang | nol | beban promo |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan | pool 4–9 termasuk bagian mengikuti kegiatan |
| Pembelian barang (K-81, K-91) | nilai pembelian bruto | nol |
| Dasar PPN masukan engine (K-81) | nol | biaya penayangan + biaya pihak ketiga |
| Persediaan (K-94) | saldo barang dagang − penyisihan | nol |
| Aset operasi lain (K-95) | piutang klaim pemasok + uang muka pemasok | piutang refund |
| Liabilitas operasi lain (K-96) | utang pembiayaan persediaan | dana titipan + utang kepada penjual + utang biaya langsung + saldo iklan prabayar + utang pungutan + liabilitas poin + saldo dompet |
| Kas dibatasi (K-102) | nol | rekening penampung (K-24) |
| Beban keuangan (K-100) | bunga pembiayaan persediaan | nol |
| Upah harian (K-52) | jam dan borongan gudang | tenaga lepas harian |

Pos ekspor lain (pendapatan lain-lain engine, aset tetap engine, investasi, PPh final, koreksi fiskal, bunga dikapitalisasi) nol di kedua engine.

---
