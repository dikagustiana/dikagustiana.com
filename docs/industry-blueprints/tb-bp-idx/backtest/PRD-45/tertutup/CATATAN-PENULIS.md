# CATATAN PENULIS KEBIJAKAN: PRD-45 (engine E3, tambang terbuka batubara atau bijih)

Status: usulan. Penulis membaca rumus registry, `mesin/MESIN.md`, `CATATAN-PAKET.md`, `masukan/`, pola `PRD-11` (E3, kunci cocok penuh) dan keluaran mesin lama di `/tmp/s7/a/PRD-45/` (dibuat penyiap dari `kerja/paket/PRD-45`, masukan identik dengan `backtest/PRD-45/masukan/`; mesin **tidak** dijalankan penulis). Registry L1, L2-E3, L2-IF paket ini identik byte demi byte dengan PRD-11 (md5 sama), jadi bagian A dan F–N mengikuti `PRD-11/KEBIJAKAN.md` dengan penyesuaian bertanda †; B–E ditulis baru.

Registry dibangun ulang 20 Des 2026 (setelah keluaran lama dibuat). Penulis membaca ulang semua rumus yang pembaginya disebut "tanpa penjaga" di bagian P(b): tarif deplesi dan beban reklamasi per ton (÷ cadangan tersisa), faktor serap (÷ kapasitas normal), upah per produk (÷ jumlah jam orang), unit masuk tahap (÷ hasil kali rendemen hilir), utang royalti dan WIP (÷ hari kalender), HPP variabel (÷ volume produksi). Di registry saat ini semuanya **masih tanpa penjaga**; kalimat P(b) tetap benar. Ukuran berkas registry tidak berubah dan hitung tangan tetap cocok dengan keluaran lama, jadi rebuild tidak mengubah hitungan paket ini (yang berubah hanya BP-SKEMA.md).

Pemeriksaan sendiri:
- `hitung_tangan.py` menghitung pos engine dan lapis khusus menurut bagian B–E langsung dari `masukan/` (biaya SDM per kelompok dan penyusutan PABRIK diambil dari keluaran lama). Hasil: **429 dari 429 sel cocok**: semua 40 pos rinci, utilisasi per tahap, biaya bahan per produk × jasa, biaya selesai, memo per ton lapis khusus, royalti/deplesi/reklamasi/akresi, beban pokok ekspor engine, 23 akun TB laba rugi engine (kumulatif, O.2) dan 6 saldo TB engine, tiga bulan.
- Fakta lapis umum yang ditulis (dasar PPN masukan memuat pengeluaran properti tambang; utang usaha bahan memuat jasa; penyusutan total memuat deplesi; beban keuangan memuat akresi; liabilitas operasi lain = provisi reklamasi + utang royalti; investasi Jan −1,8 M) dicocokkan ke keluaran lama.
- `periksa_penulis.py`: semua id di dokumen sah, semua 163 input engine dan lapis khusus disebut di baris Input, tanpa penanda, tanpa fungsi rumus, rujukan K-nn terdefinisi (90 K), POS-RINCI cocok registry, 25 MUTASI terbaca parser.

## 1. Keraguan dan kemungkinan celah registry
1. **Cek dilusi bertipe CEK padahal nilainya memang 100 kal tiap bulan** (celah 1 CATATAN-PAKET). Memo saja; ditulis apa adanya di O.1.
2. **Jasa angkutan dihitung atas volume produksi** (ton keluar pemuatan), padahal labelnya "per ton jual" dan tarifnya "per ton tiba". Selisihnya masuk persediaan, bukan beban bulan itu. Ditulis apa adanya (K-24).
3. **Royalti atas harga acuan tanpa koreksi kualitas dan kanal**, dan atas volume jual, bukan ton digali; ikut skenario harga. Produk blending (4.300 kal) membayar royalti seolah 6.000 kal. Pilihan desain yang perlu dikonfirmasi pemilik (K-18).
4. **Deplesi dan reklamasi dibebankan langsung ke beban pokok, tidak lewat persediaan**, padahal dasarnya ton ROM (produksi), bukan ton jual. Di bulan penumpukan stok (Februari) beban pokok menanggung deplesi untuk ton yang belum terjual. Di PSAK deplesi lazimnya menjadi biaya produksi. Ditulis apa adanya (K-37, K-39).
5. **Utang royalti hanya dari beban bulan berjalan** (tidak menumpuk saldo bulan lalu); bila hari bayar > hari kalender, saldo tetap hanya satu bulan × rasio. Wajar untuk 20 hari.
6. **Jasa penambangan dibayar per ton masuk penggalian (cadangan digali)**, sedangkan deplesi, reklamasi, dan cek bcm memakai ton ROM (keluar penggalian). Rasio kupas per ton cadangan atau per ton ROM perlu dipastikan pemilik.
7. **Batas volume (kuota RKAB, kapasitas angkut, cadangan) tidak membatasi apa pun**, hanya cek atas volume jual (bukan produksi atau angkut).
8. **Kendaraan sarana tambang bertujuan JUAL**: penyusutannya ke beban penjualan. Kemungkinan salah tujuan di masukan; bukan wewenang penulis.
9. **Utilisasi dan faktor serap memakai shift dasar**; cek kapasitas unit crushing Februari −369 t karena cek kapasitas tidak memakai jam shift tambahan dengan cara yang sama (celah dikenal E2/E3).
10. **FSLI biaya pengolahan dan FSLI deplesi dan penyusutan sama-sama memuat penyusutan pabrik**; memo saja.
11. **Uji mutasi membaca `MUTASI.csv` di akar paket**, bukan `tertutup/MUTASI.csv`. Mandor perlu menyalinnya ke `backtest/PRD-45/MUTASI.csv` sebelum `uji_mutasi_kunci.py`.

## 2. Kalimat lapis umum yang diubah (bertanda †)
Dari pola PRD-11, isi khusus paket: K-01 (ton, bcm, liter, kWh, kal), K-07 (yang tidak diindeks: harga acuan, tarif jasa kontraktor, royalti, pengeluaran tambang, estimasi penutupan), K-08 (skenario volume dan harga ikut royalti; skenario bahan ke harga jasa), K-40 (ton dimuat), K-52 (JAM: hauling; BORONG: pemuatan; shift Februari dan Maret), K-67 (provisi umum dibedakan dari provisi reklamasi engine), K-80 (porsi kena PPN 1 di kedua kanal), K-81 (jasa sebagai pembelian bahan; pengeluaran properti tambang masuk dasar PPN masukan tanpa utang), K-82 (PPN selalu kurang bayar), K-96 (liabilitas operasi lain engine = provisi reklamasi + utang royalti), K-100 (akresi di beban keuangan), K-101 (deplesi di penyusutan total), K-102 (properti tambang di jumlah aset), K-103 (investasi memuat pengeluaran tambang; setoran royalti dan pencairan reklamasi di operasi). Bertanda tanpa perubahan isi dari PRD-11: K-44, K-45, K-56, K-64, K-65, K-66, K-84, K-85, K-90, K-94, K-95.

## 3. Blok engine: hidup, netral, memo
- Hidup dan disentuh masukan: penjualan dengan harga dari acuan dan kualitas, potongan (kontrak), klaim (spot); satu produk ikutan dari dua tahap dengan saldo awal; alur massa empat tahap; jam mesin (tiga tahap), jam orang, utilisasi; **shift tambahan crushing (Februari dan Maret)**; pool sepuluh dengan tarif ketiga pool SEMI; faktor serap dan beban kapasitas menganggur (Januari); dua jasa tanpa persediaan; energi solar dan listrik crushing; upah BULANAN, JAM, BORONG; WIP (stok ROM); barang jadi dengan susut opname; **royalti dan utang royalti; properti tambang dan deplesi; provisi reklamasi dan akresi**.
- Netral (input kosong): kontrak menurut progres, cukai dan pita, PPN hasil tembakau, cadangan NRV, kemasan beredar, harga USD, refraksi, hari stok bahan, tarif borongan per produk, rework, selisih pemakaian, produk tidak lewat tahap, penjualan internal, retur, beban penjualan khusus.
- Memo: bagian O.1.

## 4. Mutasi (`tertutup/MUTASI.csv`, 25 baris)
Semua dipilih supaya mengubah angka pada masukan ini. Dari PRD-11 dibuang yang inputnya kosong di sini (refraksi, target stok bahan) dan dua yang mirip; ditambah 11 mutasi blok tambang: royalti tidak masuk beban pokok, deplesi tidak mengurangi saldo, provisi tanpa akresi, akresi tidak masuk beban keuangan, deplesi tidak masuk penyusutan total, pengeluaran tambang tanpa PPN masukan, tarif deplesi tanpa pengeluaran bulan berjalan, deplesi atas ton masuk penggalian, beban reklamasi tanpa pengurang saldo provisi, harga daftar tanpa penyesuaian kanal, biaya pengupasan tanpa eskalasi.
Perkiraan tangkapan (belum diuji jalan karena mesin tidak dijalankan penulis): semuanya mengubah pos laporan atau akun TB. Yang perubahan laporannya paling kecil dan mungkin hanya tertangkap kunci rinci: "upah langsung dibagi menurut jam mesin" (memindah upah antarproduk; laporan berubah hanya lewat beda stok akhir; tertangkap `UPAH_PRODUK`), "target stok produk ikutan memakai bulan berjalan" (tertangkap `VOL_JUAL_IKUTAN`, `SALDO_IKUTAN`), dan "shift tambahan tanpa pembulatan ke atas" (tertangkap `SHIFT_AKTIF`, `BIAYA_SHIFT`). "Deplesi tidak masuk penyusutan total" hanya mengubah EBITDA dan arus kas operasi (pos laporan), tidak mengubah laba.

## 5. Cabang tak teruji oleh masukan ini
- Shift: batas shift cadangan tidak mengikat (dibutuhkan 1, cadangan 1); shift lebih dari satu; shift di tahap selain crushing; skenario upah atas biaya shift.
- Tahap dengan jam tersedia nol; pool dengan jumlah basis nol ke beban kapasitas menganggur; tarif pool kosong.
- Batas minimal nol pada volume produksi, pembelian jasa, dan produk ikutan terjual (semua positif); pembagi rata-rata nol; kualitas acuan nol; rendemen kosong (dianggap 1); produk tidak lewat tahap; tarif borongan per produk; rework, selisih pemakaian, refraksi, harga USD.
- Jasa dengan hari stok (persediaan jasa) dan target stok bahan bulan berikut.
- Beban reklamasi per ton nol karena saldo provisi melebihi estimasi (cabang batas minimal nol); cadangan tersisa nol (tanpa penjaga, mesin galat).
- Cek kuota bernilai negatif (volume jual di atas batas volume).
- Retur, skenario L1.17 (termasuk efek skenario harga dan volume ke royalti), porsi biaya bersama selain 1, penjualan internal.
- Rekening koran: hanya pelunasan (Januari); penarikan dan batas plafon tidak teruji.
- PPN lebih bayar, PPh badan lebih bayar, penghasilan kena pajak negatif, rugi fiskal awal, PPh 29, pajak tangguhan, PPh final.
- Bonus dibayar (bulan 12 di luar horizon); THR dibayar Maret teruji.
- Valas, derivatif, kas dibatasi, setoran modal, pencairan pinjaman, pengukuran kembali imbalan kerja, biaya bersama antarentitas, provisi umum, uang muka, talangan, komisi kanal kontrak, aset yang umurnya habis dalam horizon, sisa masa saldo awal biaya dibayar di muka.
- Semua pembanding aktual dan cek yang merujuknya (bulan BP).

## 6. Alat (semua di `tertutup/`)
- `bangun_kebijakan.py`: menyusun `KEBIJAKAN.md` dari `KEBIJAKAN-kerangka-asli.md` + `bagian_BE.md` + `bagian_OP.md` (tiap penggantian tepat sekali).
- `bangun_pos_rinci.py`: menulis `POS-RINCI.csv` (40 baris) dari registry.
- `tulis_mutasi.py`: menulis `MUTASI.csv`.
- `periksa_penulis.py`: pemeriksaan id, penanda, fungsi rumus, rujukan K-nn, POS-RINCI, MUTASI.
- `hitung_tangan.py <folder keluaran>`: hitung tangan menurut kebijakan, dibandingkan dengan keluaran mesin lama. Tidak boleh dipakai penyusun kunci.

## Revisi 11 (22 Des 2026)

**Yang mengenai paket ini:** jenis `tb`. Registry dibandingkan dengan versi sebelum revisi (arsip kerja 10): hanya engine E3 dan daftar akun yang berbeda; lapis umum, antarmuka, dan lapis khusus sama.
- Akun `BIAYA_DISERAP` lewat baris baru `L2.E3.BIAYA_KONVERSI`; `L2.E3.BIAYA_PROD` kini membaca baris itu, nilainya sama.
- Blok hak ambil-atau-bayar bahan (empat baris baru, dua akun baru), kosong. `IF_HPP`, `IF_ASET_OPS_LAIN`, dan `IF_DASAR_PPN_MASUKAN` ditambah suku yang nol di sini.

**Dokumen yang berubah:** K-17, K-34, K-95, dan O.2 (pembuka, baris `BIAYA_DISERAP`, kalimat dua akun nol, Kontrol TB). K-39 dan K-101 (deplesi) diperiksa: kalimatnya tidak pernah memuat pembayaran ambil-atau-bayar, jadi tidak diubah. Potongan di `tertutup/` disunting lalu dirakit ulang; rakitan sebelum disunting sama byte demi byte dengan KEBIJAKAN lama, yang disimpan di `KEBIJAKAN-sebelum-revisi11.md`. Perakit tidak membaca paket lain.

**Pemeriksaan (`periksa_rev11.py`, tanpa menjalankan mesin):**
- Sel lama sama: 4188 dari 4188 di `hasil.csv`, 366 dari 366 di `tb_akhir.csv`.
- `BIAYA_DISERAP` cocok 3 dari 3 bulan dengan dua cara: dari komponen per produk, dan dari biaya menurut sifat dikurangi kapasitas menganggur.
- Jumlah akun neraca nol, dan akun laba rugi + laba bersih kumulatif = `IDLE`, masing-masing 3 dari 3.

**Mutasi:** 26 baris, semua terpasang tepat satu kali. Ditambah satu: "biaya konversi diserap tanpa energi proses". Mutasi ini juga mengubah biaya produksi, karena `BIAYA_PROD` membaca baris yang sama; belum diuji dengan mesin. `POS-RINCI.csv` tetap (tidak ada id yang mati).

**Keraguan:**
- `IDLE` masih tercatat dua kali di TB; menunggu keputusan pemilik tentang akun lawannya.
- Pembayaran hak ambil-atau-bayar masuk dasar PPN masukan saat dibayar. Perlakuan pajaknya belum diputuskan dan tidak teruji di paket ini.
