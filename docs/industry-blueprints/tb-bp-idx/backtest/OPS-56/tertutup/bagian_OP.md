## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel zona × kategori yang tidak punya isian (ritel × kantor, kantor × anchor, kantor × lini) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS56.SEWA_EFEKTIF | Sewa efektif garis lurus per m² per bulan, per zona × kategori (K-10a) = tarif berlaku × (masa sewa − bulan bebas) ÷ masa sewa; **sebelum** potongan sewa; **bukan** tarif tagih. |
| L3.OPS56.TARIF_TAGIH | Tarif ditagih per m² per bulan (K-10b) = tarif berlaku × (1 − porsi luas dalam masa bebas sewa bulan itu); **tidak** diratakan dan **sebelum** potongan sewa. |
| L3.OPS56.TOR_TARIF | Tarif sewa bagi hasil omzet per kategori (K-15) = omzet × persen − sewa efektif zona ritel, minimal nol; hanya **kelebihan** di atas sewa pokok; belum dikali porsi luas bagi hasil. |
| L3.OPS56.M2_PERMINTAAN | Luas disewa menurut rencana per zona × kategori (K-21a) = diminta − tertunda − kosong; **sebelum** pembatasan kapasitas. |
| L2.E5.KAP_BULAN | Kapasitas per zona dalam m²-bulan (K-20) = luas sewa bersih − luas tidak dapat disewakan; **tidak** dikali jumlah hari. |
| L2.E5.TERJUAL | m²-bulan disewa per zona × kategori (K-21), sesudah pembatasan pro rata; **termasuk** luas dalam masa bebas sewa; **tidak** termasuk yang ditolak. |
| L2.E5.DITOLAK | Luas ditolak per zona × kategori (K-21) = permintaan − disewa; **tidak** termasuk luas tertunda dan kosong. |
| L2.E5.OKUPANSI_TOTAL | Jumlah disewa kedua zona ÷ jumlah kapasitas kedua zona (K-21); **bukan** rata-rata okupansi per zona. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor sewa garis lurus per zona × kategori (K-10); **sebelum** potongan; **tidak** termasuk pendapatan pendukung; **bukan** nilai tagihan. |
| L2.E5.DISKON | Potongan sewa per zona × kategori (K-11); angka positif (pengurang pendapatan); **tidak** termasuk bulan bebas sewa dan amortisasi insentif. |
| L2.E5.PDPT_NETO | Pendapatan neto sewa per zona × kategori (K-14) = kotor − potongan; **tidak** termasuk pendapatan pendukung dan **tidak** dikurangi amortisasi insentif. |
| L2.E5.VOL_LAYANAN | Volume pendapatan pendukung per lini × kategori (K-23) dalam satuan lininya (m²-bulan, kWh, kendaraan, hari); dihitung dari luas **disewa**. |
| L2.E5.PDPT_LAYANAN | Pendapatan pendukung per lini × kategori (K-15) = volume × tarif; **tanpa** potongan, indeks, dan PPN. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per kategori (K-16) = sewa neto kedua zona + kelima lini pendukung − **amortisasi insentif**; **termasuk** selisih sewa garis lurus; **tidak** dikurangi komisi agen dan sewa di muka. |
| L2.E5.SELISIH_SEWA | Selisih sewa bulan itu per kategori (K-10b) = luas disewa × (sewa efektif − tarif tagih); bertanda, boleh negatif; **tidak** dikurangi potongan; sudah termasuk di pendapatan. |
| L2.E5.SALDO_SEWA_GL | **Saldo** aset sewa garis lurus per kategori (K-10b) = lalu + selisih bulan itu; **termasuk** saldo pembuka; **bukan** aset kontrak (K-19a). |
| L2.E5.INSENTIF_AMORT | Amortisasi kontribusi fit-out bulan itu per kategori (K-16a), mulai bulan pembayaran; mengurangi pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_INSENTIF | **Saldo** insentif sewa ditangguhkan per kategori (K-16a) = lalu + dibayar − amortisasi; **termasuk** saldo pembuka yang tidak bergerak. |
| L3.OPS56.MUKA_SEWA | Sewa **diterima** di muka bulan itu per kategori (K-18) = porsi × pendapatan **kotor** sewa garis lurus; **tidak** termasuk pendapatan pendukung; **tidak** dikurangi potongan; tanpa PPN. |
| L2.E5.DIAKUI_MUKA | Sewa di muka yang **diperhitungkan** bulan itu per kategori (K-18), mulai bulan penerimaan; **bukan** tambahan pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** sewa diterima di muka per kategori (K-18) = lalu + diterima − diperhitungkan; **termasuk** saldo pembuka yang tidak bergerak; **tidak** termasuk uang jaminan. |
| L3.OPS56.DEPOSIT_MASUK | Uang jaminan **diterima** bulan itu per kategori (K-19 langkah 1); dasarnya **termasuk** luas perpanjangan. |
| L3.OPS56.DEPOSIT_KELUAR | Uang jaminan atas unit yang diserahkan kembali (K-19 langkah 2), **sebelum** dipecah menjadi dikembalikan dan dipotong; **tidak** termasuk unit yang diperpanjang. |
| L2.E5.SALDO_DEPOSIT | **Saldo** uang jaminan per kategori (K-19) = lalu + diterima − dikembalikan − dipotong; **tidak** termasuk sewa di muka. |
| L2.E5.SALDO_PROPERTI | **Saldo** properti investasi pada harga perolehan (K-16b) = lalu + perolehan; **tidak** disusutkan; **tidak** termasuk aset tetap di register. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per kategori (K-19a) = pendapatan neto **sewa** × hari belum bernota ÷ hari kalender; **tidak** termasuk pendapatan pendukung dan PPN; tidak menumpuk dari bulan lalu. |
| L3.OPS56.KOMISI_AGEN | Komisi agen sewa per kategori (K-13) = persen × masa sewa × luas baru dan perpanjangan × sewa efektif; nilai **seluruh masa sewa**, dibebankan sekaligus; **bukan** komisi lapis umum. |
| L2.E5.UPAH_VARIABEL | Upah harian dan upah juru parkir (K-52) = (jam orang **zona ritel saja** × tarif jam + jumlah kendaraan × 250) × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, BPJS, dan jam orang zona kantor; engine tanpa biaya shift. |
| L2.E5.UPAH_T | Upah langsung per zona (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang zona; **termasuk** gaji, upah harian, juru parkir, THR, bonus, BPJS. |
| L2.E5.PAKAI_M | Pemakaian bahan perawatan (K-24) dalam satuan, **bukan** rupiah. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang bahan (K-27) = (saldo Rp lalu + pembelian Rp) ÷ (stok lalu + jumlah dibeli); **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan bahan (K-27) = lalu + pembelian − pemakaian. |
| L2.E5.ENERGI_T | Listrik dan air **penyewa** per zona (K-28), sesudah indeks inflasi; **tidak** termasuk listrik dan air area bersama (pool 4 dan 5). |
| L2.E5.POOL_AIR_GERAK | Pool air dan utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah m²-bulan disewa kedua zona × indeks inflasi; **tidak** termasuk bagian dasar dan air penyewa. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = okupansi total ÷ okupansi normal, paling besar 1; satu angka untuk kedua zona. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah langsung, dan energi langsung. |
| L2.E5.OVH_T | Overhead per zona (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan energi langsung. |
| L2.E5.HPP_T | Beban pokok per zona (K-34) = bahan perawatan + upah langsung + energi langsung + overhead; **tidak** termasuk beban kapasitas menganggur dan komisi agen. |
| L3.OPS56.BIAYA_OPS_GEDUNG | Biaya operasi gedung = pool 4 sampai 8 penuh (bagian dasar **dan** bagian mengikuti kegiatan, sebelum faktor serap) + energi langsung kedua zona + pemakaian Rp bahan perawatan; **tidak** termasuk pool 9 (mutu), pool 10 (asuransi), semua SDM, upah juru parkir, dan penyusutan; pos memo. |
| L3.OPS56.NOI_BULAN | NOI bulanan = pendapatan neto ketiga kategori (K-16) − biaya operasi gedung (pos di atas); jadi **belum** dikurangi SDM, asuransi, mutu, komisi agen, dan penyusutan; pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM operasi dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok. Satu-satunya biaya yang lewat akun HPP adalah nilai bahan yang dipakai (K-27); nilai yang sama mengurangi akun persediaan. Beban kapasitas menganggur dicatat lagi di akunnya sendiri (IDLE) walau isinya sudah ada di akun sifat, tanpa akun lawan. Paket ini satu engine; tidak ada eliminasi.

Hubungan yang berlaku di TB setiap akhir bulan:
- jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba tahun berjalan);
- jumlah semua akun laba rugi, termasuk akun pajak = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi di paket ini: ia mencatat ulang biaya yang sudah ada di akun sifat.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor sewa garis lurus, kedua zona dan ketiga kategori (K-10), **tanpa** pendapatan pendukung; **termasuk** selisih sewa garis lurus; kredit |
| K5_PDPT_LAYANAN | pendapatan kelima lini pendukung (K-15); kredit |
| POTONGAN, KLAIM | POTONGAN = potongan sewa (K-11) **+ amortisasi insentif sewa** (K-16a), debit; KLAIM nol |
| ENERGI | listrik dan air **penyewa** kedua zona (K-28); listrik dan air area bersama **tidak** di sini |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); hanya Februari yang berisi |
| VARIANS | nol |
| JUAL_KHUSUS | komisi agen sewa ketiga kategori (K-13) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51, K-53 sampai K-55); GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | upah harian dan upah juru parkir (K-52) |
| IMBALAN | K-57 |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); bisa kredit |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | KOMISI nol (K-41); K-42; K-43 |
| GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI | beban umum tunai yang diisi (K-45); tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | bunga kredit investasi (K-70; revolver nol); bunga sewa (K-64) |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain **dan** uang jaminan penyewa yang dipotong (K-19); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); di masukan ini rugi, jadi **debit** 2,5 juta di Maret |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (manfaat = kredit) |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, semua akun K17_* | nol |
| HPP | nilai pemakaian bahan perawatan gedung kedua zona pada harga rata-rata (K-24, K-27); debit. Sama dengan pembelian bahan (K-26) dikurangi kenaikan saldo persediaan bahan. **Tidak** memuat upah, energi, overhead, dan beban kapasitas menganggur, jadi **bukan** beban pokok penjualan laporan (K-37); biaya itu ada di akun ENERGI, K5_OPS_*, SDM, dan penyusutan |
| KAPITALISASI_BUNGA | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi (K-17); bila berisi, kredit (ditulis negatif). **Nol** di paket ini, jadi BUNGA_BANK adalah seluruh bunga pinjaman |
| PPN_MASUK, PPH25 | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K5_ASET_SEWA_GL, K5_INSENTIF_TANGGUH, K5_PROP_INV | saldo aset sewa garis lurus (K-10b), saldo insentif sewa ditangguhkan (K-16a), saldo properti investasi (K-16b); debit |
| UM_JUAL, K5_JAMINAN | − saldo sewa diterima di muka (K-18; uang muka lapis umum nol); − saldo uang jaminan penyewa (K-19) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), PERS_BAHAN (K-27), K5_ASET_KONTRAK (K-19a), PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| UM_BELI, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL, K5_UTANG_PUNGUT | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per m²-bulan (tersedia dan disewa) per zona; porsi permintaan ditolak; bagian variabel beban pokok; kebutuhan staf dan jam orang tersedia; cek kapasitas, jam orang, sewa di muka, uang jaminan, mutasi bahan, dan alokasi. Margin per zona tidak memuat pendapatan pendukung.

**Memo lapis khusus:** retensi (luas diperpanjang ÷ luas habis sewa); reversi sewa (tarif baru ÷ tarif lama − 1; pasangan zona × kategori yang tidak ada menghasilkan −100% dan tidak bermakna); sewa efektif dibanding tarif acuan (bukan cek yang harus nol); okupansi atrium; biaya operasi, NOI, dan pendapatan pendukung (parkir + area promosi) per m² luas tersedia; pendapatan per m² disewa; rasio pemulihan biaya ((service charge + pemulihan utilitas) ÷ biaya operasi gedung); tingkat kapitalisasi tersirat (NOI bulanan × 12 ÷ saldo properti investasi); penyusutan operasi (pool 3); dan penjumlah ulang pendapatan sewa, service charge, pemulihan utilitas, bagi hasil omzet, parkir dan area promosi, beban gedung, uang jaminan, sewa di muka, dan piutang bruto. Penjumlah ulang yang berlabel insentif sewa ditangguhkan memuat saldo properti investasi **dan** saldo insentif. Penjumlah ulang pendapatan sewa tidak dikurangi amortisasi insentif.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: luas menurut daftar unit, okupansi akhir bulan, batas minimum sewa zona, kWh menurut meter unit dan menurut tagihan pemasok, dan luas penyewa menunggak.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS56.NLA_DAFTAR, L3.OPS56.OKUPANSI_AKHIR, L3.OPS56.BATAS_ZONA, L3.OPS56.KWH_METER, L3.OPS56.KWH_PEMASOK_LISTRIK, L3.OPS56.M2_MENUNGGAK, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E5` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| zona `t` | E5 | `zona ritel`, `zona kantor`; atribut `L2.E5.BASIS_UPAH` = `JAM`, `BULANAN` | "tipe" di engine; K-20 sampai K-34 |
| kategori penyewa `c` | E5 | `penyewa anchor`, `penyewa lini`, `penyewa kantor` | "kanal" di lapis umum; K-10 sampai K-21, K-43, K-80, K-90 |
| lini pendukung `q` | E5 | `service charge`, `pemulihan utilitas`, `sewa bagi hasil omzet`, `parkir`, `area promosi` | K-15, K-23 |
| bahan `m` | E5 | `bahan perawatan gedung` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik`, `air` | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `mekanikal elektrikal gedung`, `eskalator dan lift`, `chiller baru` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Maret), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `genset sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 (sebagai **penyewa**, bukan pemberi sewa) |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL (lewat `anggota.csv` lingkup E5); L3.OPS56.UNIT_TIPE, L3.OPS56.KANAL, L3.OPS56.LAYANAN, L3.OPS56.BAHAN, L3.OPS56.JENIS_ENERGI (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama kedua zona, kelima lini pendukung, `bahan perawatan gedung`, `listrik`, dan `air` dirujuk langsung oleh lapis khusus (K-15, K-23, K-24, K-28), jadi harus persis. Nama kategori penyewa tidak dirujuk.
- Urutan pool menentukan isi dan basis alokasinya (K-29).
- Tidak semua pasangan zona × kategori hidup: hanya ritel × anchor, ritel × lini, dan kantor × kantor. Pasangan lain tidak punya isian luas dan tarif, jadi semua angkanya nol.
- Dimensi perjanjian konsesi dan judul konten tidak diberi anggota (K-17).
- Isian teks lain: status `BP`; basis upah; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): hari jual (K-20), jumlah permintaan dan kapasitas per zona (K-21), jumlah m²-bulan disewa zona ritel (area promosi, K-23), stok lalu + jumlah dibeli (K-27), jumlah jam alat serta jumlah disewa kedua zona (K-29a), jumlah basis tiap pool (K-32), dan pembagi semua memo. Pada masukan ini semuanya tidak nol, kecuali tarif lama pada pasangan zona × kategori yang tidak hidup (hanya memo reversi sewa, O.3).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): masa sewa penyewa per kategori (K-10a), okupansi normal (K-31), jumlah jam orang kedua zona (K-33), hari kalender, umur aset, dan masa sewa genset (K-62, K-64). Pada masukan ini semuanya tidak nol. Masa insentif (= masa sewa) dan bulan sewa dibayar di muka wajib diisi pada bulan ada pembayaran atau penerimaan (K-16a, K-18); ketiga kategori terisi.

