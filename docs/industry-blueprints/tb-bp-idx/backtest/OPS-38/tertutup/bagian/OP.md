## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Pos per kelas × jenis kontrak ditulis untuk kesembilan pasangan; pasangan tanpa isian bernilai nol, kecuali disebut lain.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS38.HARI_TIDAK_SIAP | Hari tidak siap **per kapal** per kelas (K-11) = jam off-hire ÷ 24 + hari docking; **tidak** dikalikan jumlah kapal dan **tidak** termasuk hari libur atau hari tunda voyage. |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per kelas (K-11) = kapal tersedia (armada akhir bulan **lalu**) × hari siap per kapal; **tidak** termasuk kapal yang dibeli bulan itu; kapal yang dilepas bulan itu masih dihitung. |
| L3.OPS38.HARI_LAYAR | Hari layar per voyage (K-11b) = mil per voyage ÷ mil per hari layar; **hanya** kaki bermuatan, tidak termasuk ballast. |
| L3.OPS38.HARI_VOYAGE | Hari voyage per voyage (K-11b) = hari layar + hari pelabuhan + hari tunda; **termasuk** jam NOR dan jam tunggu; **tidak** termasuk hari ballast. |
| L3.OPS38.HARI_VOYAGE_RATA | Hari voyage rata-rata per kelas (K-11c), tertimbang voyage **armada sendiri**; **tidak** memuat voyage kapal carteran masuk. |
| L3.OPS38.HARGA_VOYAGE | Freight atau sewa per voyage (K-13), **sebelum** skenario harga: tarif per ton × muatan efektif, atau tarif sewa per hari × hari voyage bila tarif sewa diisi; **tidak** termasuk demurrage, potongan, dan klaim. |
| L2.E6.MUATAN_EFEKTIF | Ton per voyage (K-13) = yang lebih kecil antara tonase muat dan kapasitas muat kelas; **tidak** dikurangi susut; dihitung juga untuk sewa berjangka (walau tidak dipakai menghitung sewanya) dan nol untuk pasangan tanpa isian tonase. |
| L2.E6.PDPT_KOTOR | Pendapatan tarif dasar (K-13) = voyage terjual × freight setelah skenario; **termasuk** voyage kapal carteran masuk; **sebelum** potongan dan klaim, tanpa demurrage dan tanpa PPN. |
| L3.OPS38.JAM_LEWAT_LAYTIME | Jam lewat **per voyage** (K-14) = laytime terpakai − laytime diizinkan, minimal nol; laytime diizinkan kosong dibaca nol, jadi sewa berjangka **tidak** nol (64 dan 44 jam); **tidak** termasuk jam tunda. |
| L2.E6.PDPT_LEWAT | Pendapatan demurrage (K-14) = voyage terjual × jam lewat × tarif demurrage per jam; **termasuk** voyage kapal carteran masuk; nol untuk sewa berjangka. |
| L2.E6.KLAIM | Klaim susut muatan (K-15) = pendapatan tarif dasar × susut × rasio klaim; dasarnya **sebelum** potongan dan **tanpa** demurrage; angka positif (pengurang pendapatan). |
| L2.E6.PDPT_NETO | Pendapatan neto (K-16) = tarif dasar + tambahan (nol) + demurrage − potongan − klaim; **tidak** dikurangi komisi dan beban penjualan; **tidak** termasuk klaim asuransi yang pulih. |
| L2.E6.JARAK_TOTAL | Hari layar total per kelas (K-20) = hari layar bermuatan armada sendiri ÷ (1 − porsi ballast); **termasuk** ballast; **tidak** termasuk hari pelabuhan, hari tunda, dan voyage kapal carteran masuk. |
| L2.E6.PAKAI | Pemakaian rencana per kelas × input dalam satuan input (K-21); **termasuk** selisih pemakaian terhadap standar dan pemakaian kaki ballast. |
| L2.E6.BELI_UNIT | Jumlah dibeli per input (K-22) = pemakaian + target stok − stok lalu, minimal nol; satuan input, bukan rupiah; pelumas Januari nol. |
| L2.E6.HARGA_RATA | Harga rata-rata tertimbang per input (K-23), dari saldo lalu + pembelian bulan itu; **bukan** harga beli bulan itu; tanpa PPN. |
| L2.E6.SALDO_BAHAN | Saldo persediaan Rp akhir per input (K-23); **tidak** termasuk PPN dan kasbon. |
| L2.E6.BEBAN_BBM | Beban bunker per kelas (K-23) = pemakaian rencana bunker × harga rata-rata; **termasuk** bunker sewa berjangka dan ballast; **tidak** termasuk pelumas. |
| L2.E6.BEBAN_RUTE | Biaya pelabuhan dan agen per kelas (K-24) = voyage armada sendiri × biaya per voyage × indeks inflasi; **tidak** termasuk voyage kapal carteran masuk, uang jalan, dan penanganan muatan. |
| L2.E6.BEBAN_TANGANI | Penanganan muatan per kelas (K-24) = voyage armada sendiri × muatan **efektif** × biaya per ton × indeks inflasi; **tidak** memakai tonase muat di atas kapasitas. |
| L2.E6.SEWA_VENDOR | Sewa kapal carteran masuk per kelas (K-25) = voyage kapal carteran masuk × tarif pihak ketiga; tidak diindeks. |
| L2.E6.BEBAN_SERVIS | Servis per kelas (K-26) = (hari layar total × servis per hari layar + kapal tersedia × perawatan per bulan) × indeks inflasi; **tidak** termasuk pelumas, perbaikan darurat, docking, dan pool bengkel. |
| L2.E6.KASBON_SALDO | Saldo kasbon semua kelas (K-24) = beban uang jalan bulan itu × 7 ÷ hari kalender; **saldo**, bukan beban. |
| L2.E6.PIUTANG_KLAIM | Saldo piutang klaim asuransi semua kelas (K-27) = klaim pulih bulan itu yang belum cair + sisa klaim pulih **bulan lalu** yang belum cair (hanya bila hari klaim melebihi hari kalender bulan itu; Januari tanpa sisa bulan lalu); **saldo**; paling banyak sebesar klaim kedua bulan itu; **tidak** memuat saldo pembuka, klaim yang lebih lama, dan klaim susut pelanggan. |
| L2.E6.DOCKING_AMORT | Amortisasi docking per kelas (K-28) = cicilan saldo pembuka + cicilan pengeluaran baru; **tidak** termasuk penyusutan kapal. |
| L2.E6.DOCKING_SALDO | Saldo docking akhir per kelas (K-28), setelah amortisasi bulan itu; **tidak** termasuk nilai buku kapal. |
| L2.E6.PENY_UNIT | Penyusutan kapal kelolaan engine per kelas (K-28a) = cicilan saldo pembuka + cicilan pembelian baru; **tidak** memuat porsi kapal yang dilepas, sejak bulan lepas; **tidak** termasuk armada lama di register (pool 3) dan docking. |
| L2.E6.LABA_LEPAS | Laba (rugi) pelepasan kapal kelolaan per kelas (K-28b); rugi = negatif; **tidak** termasuk pelepasan aset register (K-63). |
| L2.E6.ASET_UNIT_SALDO | Nilai buku kapal kelolaan akhir per kelas (K-28a), setelah penyusutan dan pelepasan; **tidak** termasuk armada lama dan docking. |
| L2.E6.UPAH_VARIABEL | Upah awak harian dan premi, semua kelas (K-52) = (jam awak harian × tarif jam + voyage × premi) × indeks upah, dari voyage armada sendiri; **tidak** termasuk gaji bulanan, THR, bonus, BPJS, dan uang jalan; engine tanpa biaya shift. |
| L2.E6.UPAH_ARMADA | Upah awak per kelas (K-33) = **seluruh** biaya SDM LANGSUNG × porsi kebutuhan awak; **termasuk** upah harian dan premi, THR, bonus, BPJS; **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E6.POOL_ASURANSI | Asuransi kapal semua kelas (K-29) = Σ(kapal tersedia × premi setahun) ÷ 12 × indeks inflasi; seluruh armada termasuk unit kelolaan; **tidak** termasuk asuransi kantor (K-45). |
| L2.E6.POOL_BENGKEL_GERAK | Bagian mengikuti kegiatan pool bengkel (K-29a) = tarif × unit-hari **siap** × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E6.POOL_UTILITAS_GERAK | Bagian mengikuti kegiatan utilitas pool (K-29a) = tarif × unit-hari **siap** × indeks inflasi × (1 + skenario energi); **tidak** termasuk bagian dasar. |
| L2.E6.HARI_JALAN | Unit-hari terpakai per kelas (K-31) = Σ(voyage armada sendiri × hari voyage); **tidak** termasuk hari ballast dan voyage kapal carteran masuk. |
| L2.E6.FAKTOR_SERAP | Faktor serap (K-31) = min(1; utilisasi armada ÷ 0,80); satu angka untuk semua kelas. |
| L2.E6.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap pool dasar yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah awak, docking, dan penyusutan kapal kelolaan. |
| L2.E6.OVH_ARMADA | Overhead per kelas (K-32) = alokasi (variabel + tetap terserap) sembilan pool + bagian mengikuti kegiatan; **tidak** termasuk upah awak, servis, docking, dan beban menganggur. |
| L2.E6.HPP | Beban pokok per kelas (K-37), semua komponennya; **tidak** termasuk beban kapasitas menganggur. |
| L3.OPS38.TCE_HARI | TCE per unit-hari terpakai per kelas = (Σ jenis kontrak (pendapatan tarif dasar + tambahan + demurrage) − beban BBM − beban biaya rute) ÷ unit-hari terpakai (K-31); pendapatannya **sebelum** potongan dan klaim dan **termasuk** voyage kapal carteran masuk; **tidak** dikurangi sewa kapal carteran masuk, uang jalan, penanganan muatan, dan pelumas; pembaginya hanya armada sendiri dan tanpa hari ballast. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif). Beban dicatat **menurut sifat**: gaji awak ada di akun SDM, penyusutan armada lama di akun PENY; tidak ada akun beban pokok gabungan. Paket ini satu engine; semua akun engine diisi E6 saja, tanpa eliminasi.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah akun laba rugi **tanpa IDLE** = − laba bersih kumulatif. IDLE hanya menunjukkan bagian overhead yang tidak terserap; biayanya sudah ada di akun sifatnya (GAJI_POKOK, PENY, OVH_ARM_... dan seterusnya), jadi jangan dijumlahkan lagi.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| ARM_PDPT_DASAR | pendapatan tarif dasar semua kelas dan jenis kontrak (K-13), sebelum potongan dan klaim; kredit |
| ARM_PDPT_TAMBAHAN | nol (K-14) |
| ARM_PDPT_LEWAT | pendapatan demurrage (K-14); kredit |
| POTONGAN, KLAIM | potongan kontrak dan klaim susut muatan (K-15); debit |
| ARM_PDPT_KLAIM | klaim asuransi yang pulih (K-27); kredit |
| ARM_BBM, ARM_BAHAN_AWAT, ARM_INPUT_LAIN | beban bunker, beban pelumas, nol (K-23) |
| ARM_SERVIS, ARM_DARURAT | K-26; biaya perbaikan darurat bruto (K-27) |
| ARM_UJ, ARM_RUTE, ARM_TANGANI | uang jalan, biaya pelabuhan dan agen, penanganan muatan (K-24) |
| ARM_SEWA_VENDOR | sewa kapal carteran masuk (K-25) |
| ARM_AMORT_DOCKING, ARM_PENY_UNIT | amortisasi docking (K-28); penyusutan kapal kelolaan (K-28a) |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_TELEMATIKA, OVH_ARM_RT | pool 4, 5, 7, 9 (K-29), jumlah penuh sebelum faktor serap |
| OVH_ARM_BENGKEL, OVH_ARM_UTILITAS | pool 6 dan 8: bagian dasar **+** bagian mengikuti kegiatan (K-29a) |
| IDLE | beban kapasitas menganggur (K-31); hanya Februari yang berisi |
| VARIANS | nol (K-36) |
| GAJI_POKOK | gaji bulanan termasuk tunjangan dan lembur, kelima kelompok (K-51); tanpa upah harian |
| UPAH_HARIAN | upah awak harian dan premi (K-52) |
| THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban akrual kelima kelompok (K-53 sampai K-55), bukan pembayarannya |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | K-41, K-42, K-43 |
| JUAL_KHUSUS | beban penjualan khusus engine (K-18) |
| CKPN_BEBAN | beban kerugian piutang (K-90); arus Februari kredit |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | beban umum tunai yang diisi (K-45), jumlah kedua departemen; tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45): 20 juta × 25% per bulan |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan register semua tujuan (K-62), tanpa docking dan kapal kelolaan; penyusutan aset hak guna (K-64) |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA, LAIN_LAIN | input bulanan (K-100); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset register (K-63) **+** kapal kelolaan engine (K-28b); di masukan ini Maret rugi neto, jadi debit |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |
| PPN_MASUK, PPH25 | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| ARM_PERS_OPS, ARM_UM_OPS, ARM_PIUTANG_KLAIM | saldo persediaan input (K-23), kasbon (K-24), piutang klaim (K-27) |
| ARM_DOCKING, ARM_ASET_UNIT | saldo docking (K-28), nilai buku kapal kelolaan (K-28a) |
| ASET_TETAP, AKUM, ADP | harga perolehan, akumulasi penyusutan (kredit), dan aset dalam penyelesaian register (K-60 sampai K-63) |
| akun neraca lain | saldo pos itu: KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI (uang muka pemasok), PREPAID, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, UM_JUAL (jumlah uang muka pelanggan), AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** kapasitas layanan per bulan, kebutuhan awak, unit lama yang dilepas lewat register, porsi unit kelolaan dilepas serta harga perolehan pembelian yang dilepas, yang masih dimiliki, dan yang disusutkan (langkah antara K-28a dan K-28b), pendapatan bersih, beban pokok, dan margin per voyage, pendapatan, beban pokok, dan margin per unit-hari siap, utilisasi per kelas, unit-hari menganggur, unit-hari tidak siap, unit-hari libur tidak beroperasi, hari ballast, bagian variabel beban pokok, dan semua cek (kapasitas, mutasi persediaan input, pemakaian lawan beban, pelepasan unit kelolaan, hari klaim, alokasi). Cek hari klaim bernilai −1 hari di Februari dan Maret; itu bukan salah hitung (K-27).

**Memo lapis khusus** (per bulan):
- Tonase bongkar per voyage = tonase muat (bukan muatan efektif) × (1 − susut muatan); tidak dipakai menghitung freight.
- Demurrage per voyage = jam melewati laytime × tarif demurrage per jam (K-14).
- BBM per voyage = hari layar per voyage ÷ (1 − porsi ballast) × standar bunker × harga rata-rata bunker; **tanpa** selisih pemakaian. Biaya voyage = BBM per voyage + biaya pelabuhan dan agen per voyage **tanpa** indeks inflasi. Karena itu keduanya tidak menyambung persis ke beban K-23 dan K-24.
- Per unit-hari siap per kelas: gaji awak (= upah awak K-33); penyusutan kapal dan docking (= alokasi pool 3 + amortisasi docking; **tidak** memuat penyusutan kapal kelolaan); biaya kapal (= upah awak + servis + overhead + amortisasi docking; juga tidak memuat penyusutan kapal kelolaan dan perbaikan darurat); margin (= margin per unit-hari siap engine).
- Hari kapal bekerja terhadap kalender = unit-hari terpakai ÷ (kapal tersedia × hari kalender).
- Saldo docking dikapitalisasi = jumlah saldo docking semua kelas. Piutang voyage = jumlah piutang usaha semua jenis kontrak (K-90, bruto).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: kapal menurut register, pemakaian input dan beban pokok menurut buku besar, nilai buku kapal kelolaan menurut buku besar, unit-hari menurut log, TCE aktual, voyage ditagih menurut faktur, hari kapal bekerja menurut voyage account, dan bunker menurut laporan noon.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL, L3.OPS38.TCE_AKTUAL, L3.OPS38.VOYAGE_FAKTUR, L3.OPS38.HARI_KERJA_AKTUAL, L3.OPS38.BBM_NOON.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E6` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kelas kapal `v` | E6 | `tug dan tongkang` (satu unit = satu set), `kapal kontainer`, `kapal kargo umum` | K-10 sampai K-37 |
| jenis kontrak `c` | E6 | `kontrak angkut per ton`, `sewa berjangka per hari`, `voyage spot` | K-12 sampai K-16; dipakai bersama lapis umum sebagai kanal (K-41, K-43, K-80, K-90, K-93) |
| input operasi `m` | E6 | `bunker` (atribut `L3.OPS38.KELOMPOK_INPUT=BBM`), `pelumas` (`L3.OPS38.KELOMPOK_INPUT=PERAWATAN`) | K-21 sampai K-23; nama `bunker` wajib persis karena menerima standar dan harga dari lapis khusus |
| pool `g` | E6 | `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan uji berkala`, `pemeliharaan pool`, `telematika`, `utilitas pool`, `rumah tangga pool` (**wajib sembilan, berurutan** seperti tabel K-29) | K-29; urutan menentukan isi dan basis alokasi; nama `penyusutan armada` dirujuk satu memo |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `armada lama tug dan tongkang`, `armada lama kapal kontainer`, `armada lama kapal kargo umum`, `peralatan bengkel baru` (keempatnya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Feb), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `lahan pool`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL (lewat `anggota.csv` lingkup E6); L3.OPS38.ARMADA, L3.OPS38.KANAL, L3.OPS38.BAHAN (catatannya diganti `anggota.csv`).

Isian teks lain: status `BP`; tanggal perolehan, bulan siap, bulan lepas, dan bulan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): jam per hari (K-11, K-11b, K-14), mil per hari layar (K-11b), jumlah voyage armada sendiri dan hari voyage rata-rata per kelas (K-11c), 1 − porsi ballast (K-20), stok lalu + jumlah dibeli tiap input (K-23), unit kelolaan bulan lalu (K-28b), voyage per hari kapal, jumlah unit-hari siap semua kelas (K-29a, K-31), jumlah basis tiap pool (K-32), dan pembagi semua memo. Pada masukan ini satu yang bernilai nol: unit kelolaan bulan lalu untuk kapal kontainer dan kapal kargo umum, sehingga nilai buku per unit, porsi unit dilepas, dan pelepasannya nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat): utilisasi kapasitas normal (K-31), jumlah kebutuhan awak semua kelas (K-33), sisa umur manfaat yang diisi (K-28, K-28a), interval manfaat docking di bulan ada pengeluaran (K-28), umur manfaat kapal di bulan ada pembelian (K-28a), umur aset register dan masa sewa (K-62, K-64), dan hari kalender. Pada masukan ini semuanya tidak nol. Interval docking terisi juga untuk kelas dan bulan tanpa pengeluaran; itu tidak berpengaruh.
