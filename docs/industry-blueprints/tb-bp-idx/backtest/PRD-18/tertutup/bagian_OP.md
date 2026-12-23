## O. Engine dan lapis khusus PRD-18 yang tidak memengaruhi laporan
Pos analisis berikut adalah memo, cek, atau jumlah ulang dan tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (jam tersedia × kapasitas per jam, juga versi termasuk shift tambahan), jam efektif, kebutuhan operator per stasiun, jam orang tersedia, stasiun penentu (nama), harga neto per liter, margin per liter dan persennya, bagian variabel beban pokok dan overhead variabel per produk (dipakai analisis titik impas lapis umum), dan semua cek (kapasitas liter, kapasitas jam mesin, jam orang, alokasi habis, upah utuh, mutasi bahan, mutasi barang jadi);
- di lapis khusus: utilisasi per stasiun, penyusutan pabrik per liter dan biaya tunai per liter, harga neto, beban pokok, bahan, upah, energi, overhead, WIP, pigmen, tinter, kemasan, dan jam mesin per liter, margin dan selisih harga dengan bahan per liter, overhead per jam mesin, bauran volume per produk, volume jual dalam liter, selisih pemakaian bahan dalam rupiah, biaya kapasitas menganggur, dan persediaan total.

Analisis titik impas lapis umum (biaya variabel, biaya tetap, margin kontribusi, titik impas, leverage operasi, margin keamanan) juga memo.

Pembanding aktual (kuantitas surat jalan dan diterima, pemakaian aktual per bahan, mutasi barang jadi menurut GL, input, hasil baik, dan reject fisik, penjualan bruto menurut GL, kelompok akun GL untuk overhead pabrik, biaya produksi menurut GL dan kartu biaya, pemakaian bahan menurut GL) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai. Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD18.SJ_AKTUAL, L3.PRD18.TERIMA_AKTUAL, L3.PRD18.PAKAI_AKTUAL, L3.PRD18.GL_MUTASI_JADI, L3.PRD18.INPUT_FISIK, L3.PRD18.BAIK_FISIK, L3.PRD18.REJECT_FISIK, L3.PRD18.PDPT_GL, L3.PRD18.KELOMPOK_GL, L2.E2.GARANSI_PAKAI_GL.

**Isi akun TB laba rugi (tambahan revisi 11).** Tanda: debit positif, kredit negatif. Neraca saldo pembuka hanya berisi akun neraca, jadi saldo akun laba rugi = **jumlah kumulatif** Januari sampai bulan itu. Beban dan akun pengurang pendapatan (potongan, klaim, retur) positif; pendapatan dan akun pengurang beban negatif. Biaya pabrik dicatat penuh **menurut sifatnya** di akun gaji, upah, BPJS, penyusutan, overhead, dan energi. Bagian yang bulan itu dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang `BIAYA_DISERAP`, karena menjadi persediaan; ia baru menjadi beban lewat HPP (atau AFKIR) saat barangnya terjual atau dihapus. Jadi biaya konversi **tidak** tercatat dua kali. Yang masih tercatat ulang hanya beban kapasitas menganggur: biayanya sudah ada di akun menurut sifat dan muncul sekali lagi di IDLE, akun reklasifikasi yang belum punya akun lawan. Laporan laba rugi tetap dihitung dari kebijakan K-100, bukan dari TB.

| Akun | Isi (per bulan, lalu dikumulatifkan) |
|---|---|
| PENJUALAN | Pendapatan kotor semua produk dan kanal (K-10); kredit |
| POTONGAN, KLAIM, RETUR | K-11, K-12, K-13; debit |
| PDPT_SAMPINGAN | Penjualan afal (K-15); kredit |
| HPP | Beban pokok semua produk (K-35), tanpa beban kapasitas menganggur dan tanpa barang jadi dihapus |
| AFKIR | Barang jadi dihapus (K-35) |
| IDLE | Beban kapasitas menganggur (K-31) |
| BIAYA_DISERAP | Pengurang beban, **kredit**: biaya konversi pabrik yang bulan itu dibebankan ke produk dan masuk barang dalam proses, dijumlah atas semua produk = upah langsung per produk (K-33, seluruhnya, termasuk biaya shift tambahan) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap + bagian mengikuti kegiatan K-29a). **Tidak** termasuk biaya bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Menurut **produksi** bulan itu, bukan penjualan. |
| KAPITALISASI_BIAYA | Nol: gaji pabrik yang dikapitalisasi menjadi aset pengembangan; porsi kapitalisasi kosong (K-17). Biaya konversi yang masuk persediaan bukan di akun ini, melainkan di BIAYA_DISERAP. |
| ENERGI | Energi proses semua produk (K-28) |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | Pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a) |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | Pool 7, 8, 9, 10 (K-29) |
| GAJI_POKOK, THR, BONUS | Gaji bulanan termasuk lembur (K-51), THR (K-53), bonus (K-54), lima kelompok |
| UPAH_HARIAN | Upah harian dan borongan kelompok LANGSUNG, **termasuk** biaya shift tambahan (K-52) |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | Iuran BPJS perusahaan per program (K-55), lima kelompok |
| IMBALAN | Beban imbalan kerja (K-57) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | K-40, K-41, K-42, K-43, dan beban kerugian piutang (K-90) |
| GA_SEWA_KANTOR, GA_PROFESIONAL, GA_ATK | Beban umum tunai pos itu (K-45); akun GA_ lain nol |
| PENY, PENY_ROU | Penyusutan semua aset tetap (K-62) dan aset hak guna (K-64), semua tujuan |
| AMORT_PREPAID | Amortisasi biaya dibayar di muka (K-65) |
| BUNGA_BANK, BUNGA_SEWA | Bunga pinjaman berjangka dan revolver (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA, LAIN_LAIN, LABA_JUAL_ASET | Pendapatan bunga, pendapatan lain-lain (K-100), dan laba pelepasan aset (K-63); kredit bila pendapatan atau laba |
| PAJAK_KINI | Beban pajak kini (K-83) |

Akun laba rugi lain (PROVISI_BEBAN, PAJAK_TANGGUHAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, JASA_MANAJEMEN, JUAL_KHUSUS, VARIANS, BEBAN_NRV, semua K18_, K20_, dan K3_ beban) bernilai nol.

**Hubungan kontrol TB**, berlaku setiap akhir bulan:
- Jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba berjalan).
- Jumlah semua akun laba rugi = −(laba bersih kumulatif sejak Januari) + saldo akun IDLE. Tanpa akun IDLE, jumlahnya tepat minus laba bersih kumulatif. IDLE satu-satunya akun reklasifikasi yang terisi di paket ini.
- Besar BIAYA_DISERAP (tanpa tanda) = biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) + penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) + ketujuh akun OVH_ + ENERGI − IDLE, semuanya kumulatif.
- HPP + AFKIR = biaya bahan yang dipakai (K-27) + besar BIAYA_DISERAP − kenaikan saldo barang dalam proses dan barang jadi sejak saldo pembuka, semuanya kumulatif. Karena itu BIAYA_DISERAP tidak sama dengan bagian konversi di beban pokok; selisihnya adalah perubahan persediaan.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutannya bermakna.
- Produk `p` (lingkup `E2`), satuan liter: `cat dekoratif air`, `cat dekoratif solvent`, `cat industri dan coating`, `kimia formulasi`.
- Kanal `c` (lingkup `E2`, dipakai bersama lapis umum untuk piutang, porsi kena PPN, cadangan kerugian, komisi, pengiriman, listing): `distributor dan toko cat`, `kontraktor dan proyek`, `pabrik pengguna`, `ritel modern`, `daring`.
- Stasiun `s` (lingkup `E2`), **urutan dari hulu ke hilir** (K-21): `penimbangan dan premix`, `dispersi dan penggilingan`, `let-down dan tinting`, `blending kimia`, `uji dan pengisian`. Atribut per stasiun (di kolom atribut dan di isian, nilainya sama):
  - golongan stasiun menurut dasar jam mesin (L3.PRD18.GRUP_STASIUN): `GILING` untuk dispersi dan penggilingan, `LAIN` untuk stasiun lain (K-22);
  - basis upah (L3.PRD18.BASIS_UPAH_L3): `BULANAN` (penimbangan, dispersi, blending), `JAM` (let-down dan tinting), `BORONG` (uji dan pengisian) (K-33);
  - titik pakai bahan proses (L2.E2.STASIUN_PROSES, isian): `YA` hanya untuk let-down dan tinting (K-25).
- Rute (L2.E2.TIDAK_LEWAT, isian per produk × stasiun, nilai `YA`): ketiga produk cat tidak melewati blending kimia; kimia formulasi tidak melewati dispersi dan penggilingan serta let-down dan tinting. Pasangan lain dilewati (K-21).
- Bahan `m` (lingkup `E2`): `titanium dioksida`, `pigmen dan ekstender`, `resin dan binder`, `pelarut dan air`, `aditif` (kelompok `FORMULA`, basis pakai `MASUK`); `bahan aktif kimia` (`AKTIF`, `MASUK`); `tinter` (`TINTER`, `PROSES`); `kaleng dan kemasan` (`KEMASAN`, `BAGUS`). Kelompok bahan (L3.PRD18.KELOMPOK_BAHAN) ada di kolom atribut dan di isian; basis pakai (L2.E2.BASIS_PAKAI) hanya di isian (K-24, K-25).
- Jenis energi `j` (lingkup `E2`): `listrik`, `uap`.
- Pool `g` (lingkup `E2`), **wajib sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.
- Lapis umum (lingkup `L1`): kelompok SDM `k` = `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis); tujuan `u` = `PABRIK`, `JUAL`, `UMUM` (wajib persis); departemen `d` = `keuangan dan umum`; aset `a` dengan atribut tujuan (L1.11.TUJUAN): `mesin dispersi dan giling`, `tangki dan mesin pengisian`, `mesin giling baru` (PABRIK), `kendaraan distribusi` (JUAL), `peralatan kantor` (UMUM); sewa `l` = `gudang barang jadi` (tujuan PABRIK, sehingga penyusutan aset hak gunanya masuk pool 3); fasilitas `f` = `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Anggota lingkup `E2` mengisi dimensi engine dan menggantikan daftar di catatan dimensi lapis khusus.
Input (dimensi): L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL, L3.PRD18.PRODUK, L3.PRD18.KANAL, L3.PRD18.STASIUN, L3.PRD18.BAHAN, L3.PRD18.JENIS_ENERGI.

**(b) Pembagi yang bisa nol dan perlakuannya.** Pembagi tanpa penjaga membuat mesin memberi **galat** (bukan nol) yang merambat ke laporan. Pada masukan ini tidak ada yang nol:
- utilisasi kapasitas normal (K-31): diisi 85%;
- jumlah jam orang semua produk (K-33, alokasi sisa upah langsung): tidak nol karena semua produk berproduksi setiap bulan;
- produksi bagus per produk (bagian variabel beban pokok, memo titik impas lapis umum): tidak nol di setiap produk dan bulan;
- jumlah biaya produksi semua produk (pembagian varians, K-36): tidak nol.

Pembagi yang dijaga (hasil nol bila penyebut nol, tanpa galat): stok awal + pembelian bahan (K-27), stok jadi awal + produksi (K-35), jumlah basis tiap pool (K-31, K-32: pool tanpa basis menjadi beban kapasitas menganggur), jumlah jam mesin untuk bagian mengikuti kegiatan (K-29a), jam mesin stasiun untuk biaya shift per produk (K-33), jam tersedia (utilisasi, K-22), jam per shift tambahan (K-22a), liter per batch (K-22, K-24), 1 − susut terima (K-26), jam kerja kotor (K-20a), dan produksi bagus di semua rasio per liter lapis khusus (O). Hari kalender tidak pernah nol.
