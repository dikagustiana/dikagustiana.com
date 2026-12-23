## O. Pos memo, isi akun TB laba rugi, dan definisi pos rinci

### O.1 Engine dan lapis khusus PRD-45 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: susut tak terpakai per tahap, kapasitas input per bulan (shift dasar dan termasuk shift tambahan), kebutuhan operator (termasuk operator shift tambahan) dan jam orang tersedia, tahap penentu (nama), harga bersih per ton, margin per ton dan margin kotor per produk, bagian variabel beban pokok (HPP variabel; di ekspor lapis umum royalti dihitung seluruhnya variabel), upah variabel dan overhead variabel per produk, jam mesin per shift dan kekurangan jam, jam tersedia termasuk shift tambahan, dan semua cek (rendemen, kapasitas mesin, kapasitas input, jam orang, kredit produk ikutan, mutasi bahan, mutasi barang jadi, mutasi produk ikutan, alokasi habis, neraca massa);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, tingkat leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus:
  - batas volume = nilai terkecil dari kuota produksi RKAB, kapasitas angkut bulanan, dan cadangan tersisa; cek kuota = min(0; batas volume − volume jual total). Batas ini **tidak** membatasi volume jual atau produksi; ia hanya cek (di masukan ini nol tiap bulan);
  - umur cadangan (tahun) = cadangan tersisa ÷ (volume jual total × 12); nol bila volume jual nol;
  - dilusi kualitas = kualitas jual ÷ kualitas rencana − 1 (nol bila kualitas rencana nol, lalu dikurangi 1); cek dilusi = kualitas rencana − kualitas jual (bertipe cek tetapi bernilai 100 kal per satuan tiap bulan karena dilusi memang disengaja);
  - biaya pengupasan per ton dan harga jasa penambangan per ton (sama dengan K-25);
  - biaya pengolahan per ton produk = (energi proses + overhead per produk) ÷ volume produksi; biaya angkut per ton produk = biaya jasa angkutan produk itu ÷ volume produksi; energi per ton barang jadi = energi proses ÷ volume produksi; semuanya nol bila volume produksi nol;
  - royalti per ton jual = beban royalti ÷ volume jual total; volume jual total = jumlah volume jual semua produk dan kanal; jam pengolahan terpakai = jam mesin tahap crushing;
  - deplesi dan penyusutan per ton jual = (deplesi + pool penyusutan pabrik) ÷ volume jual total;
  - harga jual bersih per ton = pendapatan neto produk ÷ volume jual produk; biaya per ton termasuk royalti, deplesi, dan reklamasi = biaya rata-rata per ton barang jadi (K-35) + (royalti + deplesi + penambahan provisi) ÷ volume jual total; margin kotor per ton = harga jual bersih − biaya per ton itu;
  - rendemen kumulatif = volume produksi ÷ input produksi; selisih biaya produksi total = varians (nol di BP);
  - peta FSLI (pendapatan batubara atau bijih, jasa penambangan, biaya pengolahan, jasa angkutan, royalti, deplesi dan penyusutan, persediaan ROM dan produk, provisi reklamasi, persediaan dan pendapatan produk ikutan). Peta FSLI hanya menjumlah ulang pos engine. FSLI biaya pengolahan (overhead + energi) dan FSLI deplesi dan penyusutan (deplesi + pool penyusutan pabrik) sama-sama memuat penyusutan pabrik yang sudah dialokasi, jadi keduanya tidak boleh dijumlahkan. FSLI jasa penambangan dan jasa angkutan adalah biaya **produksi** (sebelum persediaan), bukan beban pokok bulan itu.

Input yang hanya dipakai memo: L3.PRD45.KUOTA_RKAB, L3.PRD45.KAP_ANGKUT, L3.PRD45.KUALITAS_RENCANA, L3.PRD45.LUAS_LAHAN.
Pembanding aktual (bcm estimasi dan survei, kualitas sertifikat, tiket ROM, timbangan pengolahan dan reject, perubahan stok ROM, timbangan berangkat dan tiba, opname stok pelabuhan, belt scale dan draft survey, deplesi, akresi, dan beban pokok menurut buku besar, luas lahan survei) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek-cek itu tidak dijaga status bulan sehingga di bulan BP bernilai bukan nol; abaikan). Provisi reklamasi menurut buku besar (L3.PRD45.PROVISI_AKT) juga hanya pembanding.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD45.BCM_ESTIMASI_AKT, L3.PRD45.BCM_SURVEI_AKT, L3.PRD45.KUALITAS_FINAL_AKT, L3.PRD45.ROM_TIKET_AKT, L3.PRD45.ROM_MASUK_AKT, L3.PRD45.PRODUK_OLAH_AKT, L3.PRD45.REJECT_OLAH_AKT, L3.PRD45.DELTA_STOK_ROM_AKT, L3.PRD45.TON_BERANGKAT_AKT, L3.PRD45.TON_TIBA_AKT, L3.PRD45.OPNAME_AKTUAL, L3.PRD45.BELT_AKT, L3.PRD45.DRAFT_AKT, L3.PRD45.DEPLESI_BUKU_AKT, L3.PRD45.LUAS_AKT, L3.PRD45.AKRESI_BUKU_AKT, L3.PRD45.HPP_GL, L3.PRD45.PROVISI_AKT.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah (tidak ada saldo pembuka akun laba rugi). Tanda: debit positif, kredit negatif. Akun beban (kecuali pengurang beban `BIAYA_DISERAP`) dan akun pengurang pendapatan (potongan, klaim, retur) bersaldo debit; akun pendapatan bersaldo kredit (angka negatif). Biaya pabrik (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh **menurut sifat** di akunnya masing-masing. Bagian yang dibebankan ke produk dikeluarkan lagi lewat akun pengurang beban `BIAYA_DISERAP`, lalu kembali sebagai beban pokok di akun HPP, AFKIR, atau HPP_IKUTAN saat barang keluar dari persediaan. Jadi biaya pabrik yang diserap produk tidak tercatat dua kali; selisih antara `BIAYA_DISERAP` dan bagian konversi di beban pokok adalah perubahan persediaan. Biaya jasa kontraktor tidak punya akun laba rugi sendiri: ia hanya muncul lewat HPP. Semua akun diisi oleh engine E3 dan lapis umum paket ini saja (tanpa eliminasi).

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10) |
| POTONGAN | potongan dagang (K-11) |
| KLAIM | klaim pelanggan (K-12) |
| RETUR | retur (K-13; nol) |
| PDPT_SAMPINGAN | − penjualan produk ikutan, harga penuh (K-15) |
| HPP | beban pokok kedua produk (K-35), tanpa kapasitas menganggur, susut opname, produk ikutan, royalti, deplesi, dan reklamasi |
| AFKIR | susut opname barang jadi (K-35) |
| IDLE | beban kapasitas menganggur (K-31) |
| VARIANS | varians produksi (nol di BP) |
| HPP_IKUTAN | beban pokok produk ikutan terjual (K-23b) |
| K3_ROYALTI | beban royalti (K-18) |
| K3_DEPLESI | deplesi properti tambang (K-39) |
| K3_BEBAN_PROVISI | penambahan provisi reklamasi (K-39a), tanpa akresi |
| K3_AKRESI | akresi provisi reklamasi (K-39a) |
| BIAYA_DISERAP | − biaya konversi yang diserap ke persediaan = −(upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32: alokasi pool terserap + bagian mengikuti kegiatan)), jumlah semua produk. Pengurang beban: bersaldo kredit, ditulis negatif. Dihitung dari **produksi** bulan itu, bukan penjualan. **Tidak** termasuk biaya jasa kontraktor, kapasitas menganggur (K-31), dan kredit produk ikutan; tidak dikurangi perubahan barang dalam proses |
| ENERGI | energi proses semua produk dan tahap (K-28), penuh sebelum kapitalisasi |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a), penuh |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7–10 (K-29), penuh |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG **termasuk** biaya shift tambahan (K-52) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY | penyusutan aset tetap lapis umum semua tujuan (K-62); **tidak** termasuk deplesi |
| PENY_ROU | penyusutan aset hak guna semua tujuan (K-64) |
| KIRIM, KOMISI, PROMOSI, LISTING | K-40, K-41, K-42, K-43 |
| CKPN_BEBAN | beban kerugian piutang (K-90; bisa negatif bila cadangan turun) |
| JUAL_KHUSUS | beban olah dan jual produk ikutan (K-15) + beban penjualan khusus engine (kosong) |
| GA_SEWA_KANTOR, GA_ATK, GA_PROFESIONAL (dan GA_ lain, nol) | beban umum tunai per pos (K-45) |
| AMORT_PREPAID | amortisasi biaya dibayar di muka (K-65) |
| JASA_MANAJEMEN | alokasi biaya bersama (nol) |
| LABA_JUAL_ASET | − laba pelepasan aset tetap (K-63); rugi tampil positif |
| LAIN_LAIN | − pendapatan (beban) lain-lain input (K-100) |
| PROVISI_BEBAN | beban provisi umum (K-67; nol) |
| PDPT_BUNGA | − pendapatan bunga |
| BUNGA_BANK | bunga pinjaman berjangka dan revolver (K-70) |
| BUNGA_SEWA | bunga sewa (K-64) |
| SELISIH_KURS, DERIVATIF_LR, PPH_FINAL, PAJAK_TANGGUHAN | nol di masukan ini |
| PAJAK_KINI | beban pajak kini bulanan (K-83) |

`K3_BEBAN_HAK_BAHAN` (beban pokok ambil-atau-bayar bahan) dan akun neraca `K3_HAK_BAHAN` (uang muka hak ambil-atau-bayar bahan) bernilai nol karena blok itu kosong di paket ini (K-17).

**Kontrol TB** (berlaku tiap bulan):
1. Jumlah semua akun neraca = nol.
2. Jumlah semua akun laba rugi, termasuk `PAJAK_KINI` = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`.

`IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini. Isinya overhead tetap yang tidak terserap (K-31), yang sudah tercatat di akun gaji, penyusutan, dan overhead, dan belum punya akun lawan. Karena itu hanya jumlah inilah yang tercatat dua kali di TB.

### O.3 Definisi pos rinci (`POS-RINCI.csv`)
Satuan "unit" di registry berarti ton (produk, produk ikutan, jasa kontraktor). Tiap definisi menyebut yang termasuk dan yang tidak.
- L2.E3.INPUT_STASIUN [p,s]: ton masuk tahap per produk (K-21); termasuk ton yang nanti menjadi susut dan produk ikutan; untuk penggalian = ton cadangan yang digali, bukan ton ROM.
- L2.E3.VOL_PROD [p]: ton barang jadi keluar tahap pemuatan (K-23); tidak termasuk produk ikutan.
- L2.E3.JAM_MESIN [s]: jam mesin dibutuhkan per tahap, semua produk (K-22); tidak dibatasi jam tersedia; penggalian nol.
- L2.E3.JAM_TERSEDIA [s]: jam tersedia shift **dasar** sesudah henti (K-20); tidak termasuk shift tambahan.
- L2.E3.UTIL_PENENTU: utilisasi tertinggi antartahap terhadap shift dasar (K-22); tidak dibatasi 1.
- L2.E3.SHIFT_AKTIF [s]: jumlah shift tambahan dibuka, bilangan bulat (K-22a); tidak termasuk shift dasar.
- L2.E3.BIAYA_SHIFT [s]: biaya shift tambahan tahap sesudah indeks upah (K-22a); tidak termasuk upah harian, borongan, atau gaji.
- L2.E3.JAM_MESIN_P [p]: jam mesin produk, jumlah keempat tahap (K-22); tidak termasuk jam shift tambahan yang tidak terpakai.
- L2.E3.JAM_ORANG_P [p]: jam orang produk, jumlah keempat tahap termasuk penggalian (K-22); tidak termasuk jam operator shift tambahan.
- L2.E3.VOL_IKUTAN [b]: ton produk ikutan terbentuk di penggalian dan crushing, semua produk (K-23a); tidak termasuk stok awal.
- L2.E3.KREDIT_IKUTAN [p]: nilai NRV produk ikutan asal produk itu (K-23a); bukan pendapatan produk ikutan.
- L2.E3.VOL_JUAL_IKUTAN [b]: ton produk ikutan terjual (K-23b); tidak termasuk susut.
- L2.E3.PDPT_IKUTAN [b]: penjualan produk ikutan pada harga penuh (K-15); tidak dikurangi biaya olah dan jual, tanpa PPN.
- L2.E3.HPP_IKUTAN [b]: beban pokok produk ikutan terjual pada nilai rata-rata (K-23b); tidak termasuk biaya olah dan jual.
- L2.E3.SALDO_IKUTAN [b]: saldo Rp persediaan produk ikutan akhir bulan (K-23b); bukan persediaan produk utama.
- L2.E3.PAKAI_M [m]: pemakaian per jasa, semua produk, dalam ton (K-24); jasa penambangan atas ton masuk penggalian, jasa angkutan atas volume produksi.
- L2.E3.HARGA_BAHAN [m]: harga jasa per ton sesudah skenario (K-25); untuk jasa penambangan termasuk biaya pengupasan dengan eskalasi BBM dan tarif gali; tanpa PPN.
- L2.E3.BELI_RP [m]: nilai pembelian jasa tanpa PPN (K-26); sama dengan biaya jasa bulan itu karena jasa tidak disimpan.
- L2.E3.ENERGI [p]: energi proses produk (solar dan listrik crushing) sesudah indeks inflasi (K-28); tidak termasuk pool listrik pabrik.
- L2.E3.UPAH_VARIABEL: upah harian (tahap hauling) dan borongan (tahap pemuatan) engine sesudah indeks upah (K-33); **tidak** termasuk biaya shift tambahan dan gaji bulanan.
- L2.E3.UPAH_PRODUK [p]: seluruh biaya SDM LANGSUNG yang dialokasi ke produk (K-33); termasuk gaji bulanan, upah harian dan borongan, biaya shift tambahan, THR, bonus, dan BPJS kelompok LANGSUNG.
- L2.E3.POOL_LISTRIK_GERAK, L2.E3.POOL_PEML_MESIN_GERAK: bagian mengikuti kegiatan pool 4 dan 6 (K-29a); tidak termasuk bagian dasar.
- L2.E3.OVH_GERAK [p]: jumlah ketiga bagian mengikuti kegiatan (pool 4, 5, 6) yang dibebankan ke produk menurut jam mesin (K-29a); tidak termasuk alokasi bagian dasar.
- L2.E3.FAKTOR_SERAP: min(1; utilisasi penentu ÷ kapasitas normal) (K-31); tidak memakai jam shift tambahan.
- L2.E3.IDLE: beban kapasitas menganggur (K-31); tidak masuk persediaan.
- L2.E3.OVH_PRODUK [p]: alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses, jasa kontraktor, upah langsung, kapasitas menganggur, dan deplesi.
- L2.E3.BIAYA_PROD [p]: biaya produksi bulan itu sesudah dikurangi kredit produk ikutan (K-34); tidak termasuk WIP awal, royalti, deplesi, dan reklamasi.
- L2.E3.SALDO_WIP [p]: saldo Rp barang dalam proses (stok ROM dan produk di area olah) akhir bulan (K-34).
- L2.E3.HPP_UNIT [p]: biaya rata-rata per ton barang jadi (K-35); tidak termasuk royalti, deplesi, dan reklamasi.
- L2.E3.HPP [p]: beban pokok produk terjual (K-35); tidak termasuk susut opname, kapasitas menganggur, produk ikutan, royalti, deplesi, dan reklamasi.
- L2.E3.AFKIR [p]: susut opname barang jadi dalam Rp (K-35).
- L2.E3.SALDO_JADI [p]: saldo Rp barang jadi (stok pelabuhan) akhir bulan (K-35).
- L2.E3.PDPT_NETO [p,c]: pendapatan neto sesudah potongan, klaim, dan retur (K-14); tanpa PPN, tidak termasuk produk ikutan.
- L2.E3.SALDO_ASET_LAIN: saldo properti tambang akhir bulan sesudah pengeluaran dan deplesi (K-39); tidak termasuk aset tetap lapis umum.
- L2.E3.SALDO_PROVISI_LAIN: saldo provisi reklamasi akhir bulan termasuk akresi dan sesudah pencairan (K-39a); tidak termasuk provisi umum lapis umum.
- L2.E3.SALDO_UTANG_ROYALTI: saldo utang royalti akhir bulan = royalti bulan itu × hari bayar ÷ hari kalender (K-18); tidak memuat saldo bulan lalu.
- L3.PRD45.HARGA_DAFTAR [p,c]: harga jual daftar per ton menurut harga acuan, kualitas jual, dan penyesuaian kanal (K-10); sebelum skenario harga, potongan, dan klaim.
- L3.PRD45.TARIF_DEPLESI: tarif deplesi per ton ROM = (saldo properti awal bulan + pengeluaran bulan itu) ÷ cadangan tersisa (K-39).
- L3.PRD45.TUTUP_TON: beban reklamasi per ton ROM = sisa estimasi yang belum diprovisikan (minimal nol) ÷ cadangan tersisa (K-39a); tidak termasuk akresi.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `produk kualitas utama` (kualitas jual 5.200 kal), `produk blending kualitas rendah` (4.300 kal). Satuan produk ton. Kedua nama dirujuk lapis khusus.
- kanal `c`: `kontrak pembeli utama`, `pembeli spot`. Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim, listing).
- tahap `s`, **berurutan dari hulu**: `penggalian dan grade control`, `crushing screening dan blending`, `hauling dan stockpile pelabuhan`, `pemuatan dan tonase final`. Urutan menentukan alur massa (K-21), tahap pertama (input produksi), dan ton ROM (keluar tahap pertama). Atribut `L2.E3.BASIS_UPAH` per tahap (ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai sama): penggalian dan grade control `BULANAN`, crushing screening dan blending `BULANAN`, hauling dan stockpile pelabuhan `JAM`, pemuatan dan tonase final `BORONG` (K-33, K-52). Keempat nama dirujuk langsung oleh lapis khusus.
- bahan `m`: `jasa penambangan dan pengupasan`, `jasa angkutan` (ton). Keduanya jasa tanpa persediaan (K-26) dan dirujuk langsung oleh lapis khusus.
- produk ikutan `b`: `low grade dan fines terjual` (ton; satu jenis dari dua tahap).
- energi `j`: `solar dan genset` (liter), `listrik` (kWh); keduanya dirujuk langsung oleh lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (satu departemen; beban umum dasar diisi di sini);
- aset `a` dengan atribut `L1.11.TUJUAN`: `crusher dan conveyor` (PABRIK), `genset baru` (PABRIK; aset baru dari belanja modal Januari dan Februari, siap pakai Februari), `kendaraan sarana tambang` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `lahan stockpile pelabuhan sewaan` (PABRIK; mulai Februari; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER; saldo pembuka dilunasi di Januari).

Dimensi lain (kemasan beredar `q`, peta GL `n`) tidak punya anggota; blok yang memakainya netral. Properti tambang, provisi reklamasi, dan utang royalti tidak berdimensi (satu angka per bulan).
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, dan dimensi lapis khusus yang mengisinya L3.PRD45.PRODUK, L3.PRD45.KANAL, L3.PRD45.STASIUN, L3.PRD45.BAHAN, L3.PRD45.IKUTAN, L3.PRD45.JENIS_ENERGI.

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS), basis upah per tahap (di atas), tujuan aset dan sewa, jenis fasilitas, dan bulan (`2022-06` dan seterusnya) untuk tanggal register, bulan siap pakai, bulan lepas, dan bulan mulai sewa.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata jasa, nilai rata-rata produk ikutan, dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35). Pada masukan ini pembagi itu tidak nol untuk kedua jasa (pembelian positif), produk ikutan (punya stok awal), kedua produk, dan semua bulan.
- Harga daftar: nol bila kualitas harga acuan nol (K-10). Tidak terjadi.
- Utilisasi tahap: nol bila jam tersedia tahap nol (K-22). Shift tambahan: nol bila jam per shift nol (K-22a). Tidak terjadi. Utilisasi penggalian nol karena jam mesinnya nol, bukan karena pembagi.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi: jam orang, jam mesin, luas, dan volume produksi kedua produk positif.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): cadangan tersisa (tarif deplesi K-39 dan beban reklamasi per ton K-39a), utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), hasil kali rendemen hilir (K-21; rendemen tahap yang diisi nol), dan hari kalender (termasuk utang royalti K-18). Pada masukan ini semuanya positif.
- Pos memo per ton (biaya pengolahan, angkut, energi, royalti, deplesi dan penyusutan, biaya dan margin per ton, rendemen kumulatif, umur cadangan, dilusi) bernilai nol bila pembaginya nol; tidak terjadi. Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, jasa (tidak berpengaruh karena hari stok jasa kosong), dan produk ikutan.
