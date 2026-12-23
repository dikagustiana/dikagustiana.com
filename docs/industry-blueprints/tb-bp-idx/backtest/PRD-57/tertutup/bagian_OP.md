## O. Pos memo, isi akun TB laba rugi, dan definisi pos rinci

### O.1 Engine dan lapis khusus PRD-57 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: susut per tahap, kapasitas per bulan (jam tersedia × kapasitas per jam), kebutuhan operator dan jam orang tersedia, tahap penentu (nama), harga neto per satuan, margin per satuan dan margin kotor per produk, bagian variabel beban pokok (HPP variabel; royalti dihitung seluruhnya variabel), upah dan overhead variabel per produk, jam per shift, kekurangan jam, jam tersedia termasuk shift tambahan (sama dengan jam tersedia, karena tidak ada shift tambahan), termin bulan itu (= pendapatan neto jalur), dan semua cek (rendemen, kapasitas jam, kapasitas satuan, jam orang, mutasi bahan, mutasi barang jadi, alokasi habis, neraca volume);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus:
  - cadangan terbukti akhir menurut model = cadangan dikembangkan awal + revisi dan penemuan − produksi bagian entitas dalam boe (per produk); umur lapangan = cadangan terbukti dan mungkin awal ÷ (produksi boe × 12), nol bila produksi nol. Revisi cadangan, cadangan terbukti dan mungkin, dan cadangan akhir **tidak** dipakai tarif deplesi (K-39 memakai cadangan dikembangkan awal yang diisi per bulan);
  - hak terhadap produksi (K-11), volume tahap pertama, ekuitas, hak skema bagi hasil, hak skema gross split, hak yang dialokasikan ke penjualan (= hak × jumlah porsi jalur), posisi over/underlifting bulan itu dalam satuan (= jumlah lifting − hak terjual), dan faktor neto (K-16);
  - ambil-atau-bayar (K-19): gas terserah, kekurangan serah, tagihan, saldo model;
  - perawatan besar dibebankan dan dikapitalisasi (K-29); biaya angkat per boe = jumlah biaya produksi kedua produk ÷ jumlah produksi boe; perawatan per boe = perawatan dibebankan **sebelum** indeks inflasi ÷ produksi boe; deplesi per boe = deplesi satuan produksi ÷ produksi boe; royalti per boe = royalti ÷ produksi boe; biaya pengembangan per boe = (biaya sumur pengembangan + belanja fasilitas) ÷ cadangan dikembangkan awal; biaya penemuan per boe = biaya eksplorasi ÷ jumlah revisi cadangan; semua nol bila pembaginya nol;
  - lifting dalam boe = jumlah lifting ÷ satuan per boe; harga realisasi neto per boe = (pendapatan neto + penyesuaian hak) ÷ lifting boe; harga gas neto per mmbtu = pendapatan neto gas ÷ lifting gas; biaya per boe = beban pokok engine (K-37) ÷ lifting boe; margin per boe = harga − biaya; nol bila pembagi nol;
  - operasi bersama (K-39b): biaya sendiri, bagian mitra, piutang dan utang operasi bersama, cadangan kerugian kredit mitra; kebutuhan dana pemulihan (K-39a); estimasi pembongkaran nilai kini dan perubahannya terhadap bulan lalu;
  - peta FSLI: aset eksplorasi, aset dalam penyelesaian, dan aset dideplesi (saldo aset engine × porsi komponen), beban eksplorasi (= sumur kering dihapus), beban pokok biaya produksi dan angkat (= jumlah biaya produksi − pool pemeliharaan mesin **penuh** termasuk bagian bertarif), beban pokok perawatan besar (= pool pemeliharaan mesin penuh), deplesi (= deplesi satuan produksi), penyesuaian provisi terhadap aset (= estimasi nilai kini − saldo provisi awal), penurunan nilai, pendapatan usaha (= pendapatan kotor + penyesuaian hak), penyesuaian DMO (= − klaim), royalti, piutang usaha, piutang underlifting, liabilitas overlifting, liabilitas ambil-atau-bayar (= uang muka pelanggan gas pipa), provisi, akresi, dan kas dibatasi. Peta FSLI hanya menjumlah ulang pos engine atau lapis umum. FSLI biaya produksi dan angkat adalah biaya **produksi** (sebelum persediaan), bukan beban pokok bulan itu.

Input yang hanya dipakai memo: L3.PRD57.CAD_2P_AWAL, L3.PRD57.REVISI_CAD, L3.PRD57.DCQ_HARIAN, L3.PRD57.TOP_PCT, L3.PRD57.PULIH_TOP_VOL, L3.PRD57.LAPSE_TOP_VOL, L3.PRD57.NILAI_KALOR, L3.PRD57.ECL_PCT, L3.PRD57.PORSI_DANA.
Pembanding aktual (cadangan menurut penilai, posisi lifting menurut pembeli, dokumen pengapalan, berita acara gas, cadangan kerugian mitra menurut buku, konfirmasi mitra, deplesi dan nilai buku aset menurut buku besar, provisi menurut buku besar, produksi resmi, pendapatan dan penyesuaian hak menurut buku besar) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek itu tidak dijaga status bulan sehingga di bulan BP bernilai bukan nol; abaikan). Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD57.CAD_2P_AKT, L3.PRD57.POSISI_LIFT_AKT, L3.PRD57.BL_AKT, L3.PRD57.GAS_BAST_AKT, L3.PRD57.CKPN_MITRA_AKT, L3.PRD57.KONFIRMASI_MITRA_AKT, L3.PRD57.DEPLESI_BUKU_AKT, L3.PRD57.ASET_BUKU_AKT, L3.PRD57.PROVISI_AKT, L3.PRD57.PRODUKSI_RESMI_AKT, L3.PRD57.CAD_PENILAI_AKT, L3.PRD57.PDPT_GL_AKT, L3.PRD57.PDPT_PROGRES_GL_AKT.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah (tidak ada saldo pembuka akun laba rugi). Tanda: debit positif, kredit negatif. Akun beban (kecuali pengurang beban `BIAYA_DISERAP`) dan akun pengurang pendapatan (klaim) bersaldo debit; akun pendapatan bersaldo kredit (angka negatif). Biaya pabrik (gaji, BPJS, penyusutan, overhead, energi) dicatat penuh **menurut sifat** di akunnya masing-masing. Bagian yang dibebankan ke produk dikeluarkan lagi lewat akun pengurang beban `BIAYA_DISERAP`, lalu kembali sebagai beban pokok di akun HPP saat barang keluar dari persediaan. Jadi biaya pabrik yang diserap produk tidak tercatat dua kali; selisih antara `BIAYA_DISERAP` dan bagian konversi di beban pokok adalah perubahan persediaan. Biaya bahan kimia dan jasa angkat tidak punya akun laba rugi sendiri: ia hanya muncul lewat HPP. Semua akun diisi oleh engine E3 dan lapis umum paket ini saja (tanpa eliminasi).

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan jalur (lifting × harga, K-15) |
| KLAIM | pengurang DMO (K-14) |
| POTONGAN, RETUR | nol |
| K3_PDPT_PROGRES | − penyesuaian hak lifting semua jalur (K-16); arus bulan dengan overlifting neto bernilai positif |
| PDPT_SAMPINGAN | nol (tidak ada produk ikutan) |
| HPP | beban pokok kedua produk (K-35), tanpa kapasitas menganggur, deplesi, provisi, dan royalti |
| IDLE | beban kapasitas menganggur (K-31) |
| AFKIR, VARIANS, HPP_IKUTAN | nol |
| K3_ROYALTI | royalti dan pungutan (K-18) |
| K3_DEPLESI | deplesi satuan produksi + sumur kering dihapus + penurunan nilai (K-39) |
| K3_BEBAN_PROVISI | penambahan provisi pembongkaran (K-39a), tanpa akresi |
| K3_AKRESI | akresi provisi pembongkaran (K-39a) |
| BIAYA_DISERAP | − biaya konversi yang diserap ke persediaan = −(upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32: alokasi pool terserap + bagian mengikuti kegiatan)), jumlah semua produk. Pengurang beban: bersaldo kredit, ditulis negatif. Dihitung dari **produksi** bulan itu, bukan penjualan. **Tidak** termasuk biaya bahan kimia dan jasa angkat, kapasitas menganggur (K-31), dan kredit produk ikutan; tidak dikurangi perubahan barang dalam proses |
| ENERGI | energi proses semua produk dan tahap (K-28), penuh sebelum kapitalisasi |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a), penuh; OVH_PEML_MESIN memuat perawatan besar yang dibebankan (sesudah indeks) |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7–10 (K-29), penuh |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | nol (kedua tahap BULANAN, tanpa shift tambahan; K-52) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY | penyusutan aset tetap lapis umum semua tujuan (K-62); **tidak** termasuk deplesi |
| PENY_ROU | penyusutan aset hak guna (K-64) |
| PROMOSI | K-42 |
| KIRIM, KOMISI, LISTING, JUAL_KHUSUS | nol |
| CKPN_BEBAN | beban kerugian piutang (K-90; negatif bila cadangan turun) |
| GA_SEWA_KANTOR, GA_ATK, GA_PROFESIONAL (dan GA_ lain, nol) | beban umum tunai per pos (K-45) |
| AMORT_PREPAID | amortisasi biaya dibayar di muka (K-65) |
| JASA_MANAJEMEN | alokasi biaya bersama (nol) |
| LABA_JUAL_ASET | − laba pelepasan aset tetap (K-63); rugi tampil positif |
| LAIN_LAIN | − pendapatan (beban) lain-lain input (K-100) |
| PROVISI_BEBAN | beban provisi umum (K-67; nol) |
| PDPT_BUNGA | − pendapatan bunga |
| BUNGA_BANK | bunga pinjaman berjangka dan rekening koran (K-70) |
| BUNGA_SEWA | bunga sewa (K-64) |
| SELISIH_KURS, DERIVATIF_LR, PPH_FINAL, PAJAK_TANGGUHAN | nol di masukan ini |
| PAJAK_KINI | beban pajak kini bulanan (K-83) |

`K3_BEBAN_HAK_BAHAN` (beban pokok ambil-atau-bayar bahan) dan akun neraca `K3_HAK_BAHAN` (uang muka hak ambil-atau-bayar bahan) bernilai nol karena blok itu kosong di paket ini (K-19a).

**Kontrol TB** (berlaku tiap bulan):
1. Jumlah semua akun neraca = nol.
2. Jumlah semua akun laba rugi, termasuk `PAJAK_KINI` = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`.

`IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini. Isinya overhead tetap yang tidak terserap (K-31), yang sudah tercatat di akun gaji, penyusutan, dan overhead, dan belum punya akun lawan. Karena itu hanya jumlah inilah yang tercatat dua kali di TB.

Akun neraca yang khusus paket ini: K3_ASET_ENGINE (saldo aset minyak dan gas, K-39), K3_PROVISI_ENGINE (− saldo provisi pembongkaran), K3_UTANG_ROYALTI (− utang royalti), K3_ASET_KONTRAK (jumlah aset kontrak ketiga jalur), K3_LIAB_KONTRAK (− jumlah liabilitas kontrak), PIUTANG_TALANGAN (piutang operasi bersama, K-39b), UM_JUAL (− uang muka pelanggan, K-93), KAS_DIBATASI_LAIN (kas dibatasi, K-68). Persediaan: PERS_BAHAN (K-27), PERS_WIP (K-34), PERS_JADI (K-35); PERS_IKUTAN nol.

### O.3 Definisi pos rinci (`POS-RINCI.csv`)
Satuan "unit" di registry berarti satuan alami produk: bbl untuk minyak, mmbtu untuk gas; "satuan" bahan berarti satuan bahan kimia atau satuan jasa. Tiap definisi menyebut yang termasuk dan yang tidak.
- L3.PRD57.PRODUKSI_ENT [p]: produksi lapangan × hak partisipasi (K-10); termasuk tambahan laju sumur baru; **bukan** volume produksi engine dan bukan lifting.
- L3.PRD57.PRODUKSI_BOE [p]: produksi bagian entitas ÷ satuan per boe (K-10); dasar deplesi dan provisi; bukan lifting boe.
- L3.PRD57.PULIH_VOL [p]: volume pemulihan biaya skema bagi hasil (K-11), sebelum dibobot porsi skema; tidak termasuk bagian kontraktor atas tahap pertama dan ekuitas.
- L3.PRD57.HAK_VOL [p]: hak kontraktor tertimbang kedua skema (K-11); tidak termasuk penyimpangan lifting.
- L3.PRD57.HARGA_REAL [p,c]: harga acuan dolar × indeks eskalasi × kurs × (1 + premi jalur) (K-13); sebelum skenario harga dan sebelum pengurang DMO; terisi juga untuk pasangan produk × jalur yang porsinya nol.
- L3.PRD57.KLAIM_DMO [p,c]: persen pengurang DMO (K-14); sama di ketiga jalur untuk produk yang sama; bukan rupiah.
- L2.E3.VOL_JUAL_BP [p,c]: lifting per produk × jalur sesudah skenario (K-12); termasuk penyimpangan lifting; nol untuk pasangan yang porsinya nol.
- L2.E3.PDPT_NETO [p,c]: pendapatan kotor − pengurang DMO (K-15); tanpa PPN; tidak termasuk penyesuaian hak.
- L3.PRD57.NILAI_HAK [c]: nilai hak per jalur (K-16) = volume hak × harga sesudah skenario × (1 − persen DMO); tidak termasuk penyimpangan lifting.
- L2.E3.PDPT_PROGRES [c]: penyesuaian hak bulan itu = nilai hak − pendapatan neto jalur (K-16); positif underlifting, negatif overlifting; tidak menimbulkan piutang.
- L2.E3.SALDO_ASET_KONTRAK [c]: piutang underlifting akhir bulan, posisi neto kumulatif jalur bila positif (K-16); tidak termasuk piutang usaha.
- L2.E3.SALDO_LIAB_KONTRAK [c]: liabilitas overlifting akhir bulan, nilai mutlak posisi neto bila negatif (K-16); tidak termasuk uang muka pelanggan ambil-atau-bayar.
- L2.E3.VOL_PROD [p]: volume produksi engine keluar tahap fasilitas (K-23) = lifting + target stok tangki − stok awal; bukan produksi bagian entitas.
- L2.E3.INPUT_STASIUN [p,s]: satuan masuk tahap (K-21); untuk tahap fasilitas termasuk susut gas bakar dan suar.
- L2.E3.JAM_MESIN [s]: jam fasilitas dibutuhkan per tahap, semua produk (K-22); tidak dibatasi jam tersedia.
- L2.E3.JAM_TERSEDIA [s]: jam tersedia sesudah henti (K-20); tanpa shift tambahan.
- L2.E3.UTIL_PENENTU: utilisasi tertinggi antartahap (K-22); tidak dibatasi 1.
- L2.E3.FAKTOR_SERAP: min(1; utilisasi penentu ÷ utilisasi normal) (K-31).
- L2.E3.IDLE: beban kapasitas menganggur (K-31); tidak masuk persediaan; bukan deplesi.
- L2.E3.JAM_ORANG_P [p]: jam orang produk, jumlah kedua tahap (K-22); dasar alokasi upah langsung dan pool berbasis jam orang.
- L2.E3.PAKAI_M [m]: pemakaian bahan, semua produk, per satuan keluar (K-24); tidak termasuk target stok.
- L2.E3.BELI_RP [m]: nilai pembelian bahan tanpa PPN (K-26); untuk bahan kimia termasuk pembelian untuk target stok bulan berikut; untuk jasa sama dengan biaya pemakaian.
- L2.E3.SALDO_BAHAN [m]: saldo Rp persediaan bahan akhir bulan (K-27); jasa nol.
- L2.E3.ENERGI [p]: energi proses produk (listrik tahap angkat, gas bakar tahap fasilitas) sesudah indeks inflasi (K-28); tidak termasuk pool listrik pabrik.
- L2.E3.UPAH_PRODUK [p]: seluruh biaya SDM LANGSUNG yang dialokasi ke produk (K-33); termasuk gaji, THR, bonus, BPJS; tidak termasuk biaya SDM tidak langsung dan staf (pool 1–2).
- L2.E3.OVH_GERAK [p]: jumlah ketiga bagian mengikuti kegiatan (pool 4, 5, 6) yang dibebankan menurut jam fasilitas (K-29a); tidak termasuk alokasi bagian dasar.
- L2.E3.OVH_PRODUK [p]: alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); termasuk perawatan besar dibebankan; tidak termasuk energi, bahan, upah langsung, kapasitas menganggur, deplesi, dan royalti.
- L2.E3.BIAYA_PROD [p]: biaya produksi bulan itu (K-34); tidak termasuk WIP awal, royalti, deplesi, provisi, dan belanja modal.
- L2.E3.HPP_UNIT [p]: biaya rata-rata per satuan barang jadi (K-35); tidak termasuk royalti, deplesi, dan provisi.
- L2.E3.HPP [p]: beban pokok produk = lifting × biaya per satuan (K-35); tidak termasuk kapasitas menganggur, royalti, deplesi, dan provisi.
- L2.E3.SALDO_JADI [p]: saldo Rp barang jadi (stok tangki) akhir bulan (K-35); gas nol.
- L3.PRD57.ROYALTI_BULAN: royalti dan pungutan bulan itu atas hak porsi non-bagi-hasil × harga acuan rupiah (K-18); tidak memakai lifting, premi, atau DMO.
- L3.PRD57.TARIF_DEPLESI: tarif deplesi per boe (K-39 langkah 5); termasuk tambahan komponen dideplesi bulan itu; tidak termasuk komponen eksplorasi dan dalam penyelesaian yang belum dipindah.
- L3.PRD57.DEPLESI_BULAN: deplesi satuan produksi + sumur kering dihapus + penurunan nilai (K-39 langkah 8); tidak termasuk penyusutan aset tetap lapis umum.
- L3.PRD57.SALDO_EE: saldo komponen eksplorasi dan evaluasi akhir bulan (K-39 langkah 3); sesudah penghapusan dan pemindahan.
- L3.PRD57.SALDO_DEPL: saldo komponen dideplesi akhir bulan (K-39 langkah 9); tidak termasuk komponen eksplorasi dan dalam penyelesaian.
- L3.PRD57.PROVISI_BULAN: penambahan provisi pembongkaran bulan itu (K-39a); tidak termasuk akresi.
- L2.E3.SALDO_PROVISI_LAIN: saldo provisi pembongkaran akhir bulan termasuk akresi dan sesudah realisasi (K-39a); tidak termasuk provisi umum lapis umum.
- L3.PRD57.CAPEX_TOTAL: belanja aset minyak dan gas bulan itu (K-39 langkah 2); termasuk perawatan dikapitalisasi; tidak termasuk belanja modal aset tetap lapis umum.
- L3.PRD57.TALANGAN_MITRA: tagihan mitra bersih dari cash call bulan itu (K-39b); bukan saldo piutang (saldo = tagihan × hari tagih ÷ hari kalender).

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `minyak mentah` (bbl; 1 bbl per boe), `gas bumi` (mmbtu; 5,8 mmbtu per boe). Nama `gas bumi` dirujuk langsung lapis khusus (ambil-atau-bayar, harga gas).
- jalur `c`: `pembeli minyak mentah`, `pembeli gas pipa`, `kargo LNG`. Jalur ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, uang muka pelanggan). `pembeli gas pipa` dirujuk langsung lapis khusus.
- tahap `s`, **berurutan dari hulu**: `angkat sumur dan pemisahan`, `pengolahan fasilitas dan titik serah`. Urutan menentukan alur volume (K-21). Atribut `L2.E3.BASIS_UPAH` = `BULANAN` untuk kedua tahap (di kolom atribut `anggota.csv` dan di `isian.csv` dengan nilai sama). Kedua nama dirujuk langsung lapis khusus (sel energi).
- bahan `m`: `bahan kimia produksi` (dengan persediaan), `jasa angkat dan perawatan sumur` (tanpa persediaan); keduanya dirujuk langsung lapis khusus.
- energi `j`: `listrik fasilitas` (kWh), `gas bakar fasilitas`; keduanya dirujuk langsung lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.
- produk ikutan `b` dan kemasan `q`: **tanpa anggota** (tidak tercantum di `anggota.csv`); semua jumlah atasnya nol.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut `L1.11.TUJUAN`: `kendaraan dan alat berat lapangan` (PABRIK), `perangkat lunak reservoir` (PABRIK; aset baru dari belanja modal Januari dan Februari, siap pakai Februari), `kendaraan kantor` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `kantor pusat sewaan` (PABRIK; mulai Februari; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER; terpakai Maret).

Aset minyak dan gas, provisi pembongkaran, utang royalti, dan tagihan mitra tidak berdimensi (satu angka per bulan).
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, L2.E3.IKUTAN (kosong), L2.E3.KEMASAN (kosong), dan dimensi lapis khusus yang mengisinya L3.PRD57.PRODUK, L3.PRD57.KANAL, L3.PRD57.STASIUN, L3.PRD57.BAHAN, L3.PRD57.JENIS_ENERGI.

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS), basis upah per tahap, tujuan aset dan sewa, jenis fasilitas, dan bulan (`2022-01` dan seterusnya) untuk tanggal register, bulan siap pakai, bulan lepas, dan bulan mulai sewa. Dua isian lapis umum berupa angka dengan banyak desimal (uang muka pelanggan gas pipa dan kas dibatasi); pakai persis seperti tertulis.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata bahan dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-35). Pada masukan ini pembagi itu tidak nol untuk kedua bahan dan kedua produk di semua bulan (gas tanpa stok, tetapi volume produksinya positif).
- Produksi boe: nol bila satuan per boe nol (K-10). Volume pemulihan biaya: nol bila harga acuan rupiah nol (K-11). Pengurang DMO: nol bila harga acuan dolar × indeks nol (K-14). Tidak terjadi.
- Utilisasi tahap: nol bila jam tersedia nol (K-22). Tidak terjadi.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): jumlah cadangan dikembangkan awal (tarif deplesi K-39 dan penambahan provisi per boe K-39a), hak partisipasi (bagian mitra K-39b), utilisasi normal (K-31), jumlah jam orang semua produk (K-33), hasil kali rendemen hilir (K-21; rendemen yang diisi nol), dan hari kalender (utang royalti, piutang talangan, WIP, target stok). Pada masukan ini semuanya positif.
- Pos memo per boe dan per satuan (biaya angkat, perawatan, deplesi, royalti, pengembangan, penemuan, harga dan biaya per boe, umur lapangan, harga gas neto, margin) bernilai nol bila pembaginya nol; tidak terjadi (revisi cadangan diisi kecil setiap bulan). Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja). Porsi komponen di peta FSLI aset dibagi jumlah komponen tanpa penjaga (memo saja).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok tangki minyak (K-23) dan target stok bahan kimia (K-26).
