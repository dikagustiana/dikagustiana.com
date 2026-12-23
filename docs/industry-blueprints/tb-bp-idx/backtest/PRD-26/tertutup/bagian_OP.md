## O. Pos memo, definisi pos rinci, dan isi akun TB laba rugi

**O.1 Pos yang tidak memengaruhi laporan.** Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang, kebutuhan operator per stasiun, stasiun penentu, unit terjual per produk, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- di lapis khusus: utilisasi per stasiun dan utilisasi mesin cetak, selisih pemakaian bahan dalam rupiah, analisis per pcs (harga bersih, harga job, beban pokok, bahan, kertas, plate dan tinta, finishing, upah, energi, overhead, barang dalam proses, margin, penyusutan pabrik per pcs menurut jam mesin, biaya tunai per pcs), jam mesin per pcs hasil baik, waste kertas total (1 − volume produksi ÷ input produksi), biaya kapasitas menganggur dan persediaan total (jumlah ulang), pcs terjual, dan cek revisi (revisi terjadi − revisi ditagih per job; tidak nol bila ada revisi yang tidak ditagih, dan tidak memengaruhi laporan);
- lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + pekerja harian lawan kebutuhan operator).

Pembanding aktual (pemakaian bahan aktual, biaya job dikirim, lembar keluar gudang, lembar setara pcs lolos, lembar waste, lembar sisa kembali ke gudang, jam mesin terbebankan dan menganggur, mutasi barang jadi menurut GL, input, hasil baik, dan reject fisik, penjualan bruto menurut GL, kelompok akun GL untuk overhead pabrik) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (memo): L3.PRD26.REVISI_KALI. Input (kosong pada bulan BP): L3.PRD26.PAKAI_AKTUAL, L3.PRD26.BIAYA_JOB_DIKIRIM, L3.PRD26.LEMBAR_KELUAR, L3.PRD26.LEMBAR_LOLOS, L3.PRD26.LEMBAR_WASTE, L3.PRD26.LEMBAR_SISA, L3.PRD26.JAM_TERBEBANKAN, L3.PRD26.JAM_MENGANGGUR, L3.PRD26.GL_MUTASI_JADI, L3.PRD26.INPUT_FISIK, L3.PRD26.BAIK_FISIK, L3.PRD26.REJECT_FISIK, L3.PRD26.PDPT_GL, L3.PRD26.KELOMPOK_GL, L2.E2.GARANSI_PAKAI_GL.

**O.2 Definisi pos rinci (`POS-RINCI.csv`).** Satu kalimat per pos: apa yang termasuk dan apa yang tidak. Nilai per bulan; pos berdimensi ditulis per anggota.

| Pos | Definisi |
|---|---|
| L3.PRD26.HARGA_JOB | Harga daftar per pcs per produk × kanal menurut K-10a (harga job + revisi ditagih ÷ pcs per job), sebelum skenario harga, potongan, klaim, dan retur; sama di semua kanal dan semua bulan. |
| L3.PRD26.PLATE_PCS | Resep plate per pcs (K-24): (plate per job + plate ulang) ÷ pcs per job; tanpa selisih pemakaian dan tanpa faktor reject. |
| L3.PRD26.JAM_MESIN_CETAK | Jam mesin cetak per unit masuk cetak (K-22 golongan CETAK): bagian jalan (lembar per pcs ÷ lembar per jam) + bagian make-ready (jam make-ready ÷ pcs per job); tidak memuat jam stasiun lain. |
| L3.PRD26.HENTI_TOTAL | Persen henti stasiun (K-20): waktu henti lain + jam setup × kali setup ÷ jam kerja kotor shift dasar; tidak memuat shift tambahan. |
| L2.E2.INPUT_STASIUN | Unit masuk tiap stasiun per produk (K-21a), sebelum reject stasiun itu. |
| L2.E2.OUTPUT_STASIUN | Unit keluar tiap stasiun per produk = unit masuk × (1 − reject stasiun itu); unit keluar uji dan kemas = volume produksi. |
| L2.E2.INPUT_UNIT | Input produksi per produk = unit masuk stasiun pertama (K-21a), termasuk semua unit yang nantinya menjadi waste atau cetak ulang. |
| L2.E2.VOL_PROD | Volume produksi unit bagus (K-23); tidak termasuk waste dan reject. |
| L2.E2.STOK_JADI_UNIT | Stok barang jadi akhir bulan dalam pcs (K-23). |
| L2.E2.JAM_TERSEDIA | Jam mesin tersedia stasiun pada shift dasar sesudah henti dan setup (K-20); **tidak** termasuk jam shift tambahan. |
| L2.E2.JAM_MESIN | Jam mesin dibutuhkan stasiun = jumlah atas produk unit masuk × jam mesin per unit masuk (K-22); uji dan kemas nol. |
| L2.E2.JAM_MESIN_P | Jam mesin per produk dijumlah atas kelima stasiun (K-22); basis pool jam mesin dan tarif kegiatan. |
| L2.E2.JAM_ORANG_P | Jam orang per produk dijumlah atas kelima stasiun, termasuk stasiun berbasis BULANAN (K-22); basis pool jam orang dan sisa upah langsung. |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara stasiun terhadap jam tersedia shift dasar (K-22); tidak dikoreksi shift tambahan. |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ kapasitas normal) (K-31). |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan yang dibuka per stasiun, bilangan bulat (K-22a). |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun (K-22a), sudah diindeks upah. |
| L2.E2.SHIFT_PRODUK | Bagian biaya shift tambahan yang dibebankan ke produk menurut jam mesin di stasiun yang membuka shift (K-33 butir 2). |
| L2.E2.PDPT_KOTOR | Volume jual × harga setelah skenario (K-10), sebelum potongan, klaim, dan retur. |
| L2.E2.PDPT_NETO | Pendapatan kotor − potongan − klaim − retur (K-14); **tidak** termasuk penjualan afal. |
| L2.E2.PDPT_GRADE2 | Penjualan afal per produk (K-15), dari unit rusak total (input produksi − volume produksi). |
| L2.E2.PAKAI | Pemakaian bahan per produk × bahan dalam satuan bahan, menurut basis pakai dan sudah × (1 + selisih pemakaian) (K-25). |
| L2.E2.PAKAI_M | Pemakaian per bahan dijumlah atas produk (K-25). |
| L2.E2.BELI_RP | Pembelian bahan dalam rupiah tanpa PPN (K-26), termasuk jasa subkon. |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang bahan bulan itu (K-27). |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir bulan dalam rupiah (K-27). |
| L2.E2.UPAH_VARIABEL | Upah harian dan borongan semua produk menurut K-33 butir 1 saja (jam × tarif jam harian di stasiun JAM + unit keluar × tarif borongan di stasiun BORONG, diindeks upah); **tidak** termasuk biaya shift tambahan, yang baru ditambahkan di angka antarmuka ke lapis umum (K-38). |
| L2.E2.UPAH_VAR_PRODUK | Bagian K-33 butir 1 per produk; tanpa shift dan tanpa sisa gaji bulanan. |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = butir 1 + butir 2 + butir 3 K-33; jumlahnya sama dengan biaya SDM LANGSUNG. |
| L2.E2.ENERGI | Energi proses per produk (K-28); tidak termasuk pool listrik pabrik. |
| L2.E2.POOL_LISTRIK_GERAK | Bagian listrik pabrik yang mengikuti jam mesin (K-29a); tidak termasuk bagian dasar. |
| L2.E2.POOL_NILAI | Nilai tiap pool yang masuk pemisahan variabel/tetap dan alokasi (K-29); untuk pool 4–6 **hanya bagian dasar**, tanpa bagian mengikuti kegiatan. |
| L2.E2.IDLE | Beban kapasitas menganggur (K-31): bagian tetap pool yang tidak terserap. |
| L2.E2.OVH_GERAK | Bagian mengikuti kegiatan ketiga pool yang dibebankan ke produk menurut jam mesin (K-29a). |
| L2.E2.OVH_PRODUK | Overhead per produk = alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses dan upah langsung. |
| L2.E2.BIAYA_PROD | Biaya produksi per produk bulan itu = bahan + upah langsung + energi + overhead (K-34), sebelum perubahan WIP. |
| L2.E2.SALDO_WIP | Saldo barang dalam proses akhir bulan (K-34). |
| L2.E2.HPP_UNIT | Biaya rata-rata per pcs barang jadi bulan itu (K-35). |
| L2.E2.HPP | Beban pokok per produk = volume jual × biaya per pcs (K-35); **tidak** termasuk beban kapasitas menganggur. |
| L2.E2.SALDO_JADI | Saldo barang jadi akhir bulan dalam rupiah (K-35). |

**O.3 Isi akun TB laba rugi.** Akun laba rugi di `tb_akhir.csv` = jumlah arus sejak Januari 2027 (kumulatif dalam horizon; tidak ada penutupan karena horizon dalam satu tahun buku), debit positif dan kredit negatif. Akun biaya pabrik dicatat **menurut sifat** (gaji, penyusutan, overhead, energi). Akun BIAYA_DISERAP adalah lawan dari pencatatan menurut sifat itu: biaya pabrik yang dibebankan ke produk (biaya konversi, K-34) dikurangkan lagi dari beban, lalu masuk beban pokok (akun HPP) saat barangnya keluar dari persediaan. Jadi biaya pabrik **tidak** terhitung dua kali di TB. Nilai BIAYA_DISERAP bulan itu juga sama dengan seluruh biaya pabrik menurut sifat (biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK, penyusutan bertujuan PABRIK, pool 4–10 termasuk bagian mengikuti kegiatan, dan energi proses) dikurangi beban kapasitas menganggur. Dan setiap bulan: biaya bahan yang dipakai + biaya konversi = beban pokok produk + kenaikan saldo barang dalam proses + kenaikan saldo barang jadi (saldo rupiah).

Hubungan kontrol di setiap akhir bulan:
- jumlah semua akun **neraca** di TB sama dengan nol. Saldo laba di TB sudah memuat laba tahun berjalan, jadi akun laba rugi tidak dijumlahkan bersama akun neraca;
- jumlah semua akun **laba rugi** di TB = minus laba bersih kumulatif sejak Januari (K-100) **+ saldo akun IDLE**. IDLE satu-satunya akun reklasifikasi yang masih tanpa akun lawan di paket ini: beban kapasitas menganggur sudah tercatat menurut sifat di akun gaji, penyusutan, dan overhead, lalu tercatat sekali lagi di IDLE.

Laporan tetap dihitung dari kebijakan K-100, bukan dari TB. Semua akun di bawah berasal dari satu engine (E2) dan lapis umum; tidak ada eliminasi.

| Akun | Isi (arus per bulan, dijumlah sejak Januari) |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10), sebelum potongan, klaim, dan retur. |
| POTONGAN | + potongan dagang semua produk dan kanal (K-11). |
| KLAIM | + klaim pelanggan (K-12). |
| RETUR | + retur penjualan (K-13). |
| PDPT_SAMPINGAN | − penjualan afal semua produk (K-15). |
| HPP | + beban pokok penjualan semua produk (K-35) saja. |
| IDLE | + beban kapasitas menganggur (K-31). |
| BIAYA_DISERAP | − biaya konversi yang diserap ke persediaan bulan itu, semua produk: jumlah upah langsung per produk (K-33, ketiga bagian) + energi proses per produk (K-28) + overhead per produk (K-32, alokasi pool + bagian mengikuti kegiatan). **Tidak** termasuk biaya bahan dan **tidak** termasuk beban kapasitas menganggur (K-31). Mengikuti produksi bulan itu, bukan penjualan. Pengurang beban: kredit, ditulis negatif. |
| KAPITALISASI_BIAYA | Nol: tidak ada biaya SDM pabrik yang dikapitalisasi (K-17). |
| ENERGI | + energi proses semua produk (K-28), seluruhnya; bagian yang diserap ke persediaan dikurangkan lewat BIAYA_DISERAP, bukan di akun ini. |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | + jumlah biaya pool itu (bagian dasar + bagian mengikuti kegiatan, K-29a). |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | + biaya pool itu (dasar × indeks inflasi, K-29). |
| GAJI_POKOK | + gaji bulanan termasuk lembur kelima kelompok (K-51), termasuk kelompok pabrik. |
| UPAH_HARIAN | + upah harian dan borongan kelompok LANGSUNG **termasuk** biaya shift tambahan (K-52, K-38). |
| THR, BONUS | + akrual THR dan bonus kelima kelompok (K-53, K-54), bukan pembayarannya. |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | + iuran perusahaan per program, kelima kelompok (K-55). |
| IMBALAN | + beban imbalan kerja (K-57). |
| KIRIM, KOMISI, PROMOSI, LISTING | + pos beban penjualan masing-masing (K-40 s.d. K-43). |
| CKPN_BEBAN | + beban kerugian piutang (K-90); negatif bila cadangan turun. |
| GA_* (14 akun) | + beban umum tunai per pos (K-45); di paket ini hanya sewa kantor, ATK, dan jasa profesional yang tidak nol. |
| AMORT_PREPAID | + amortisasi biaya dibayar di muka (K-65). |
| PENY | + penyusutan aset tetap semua tujuan (K-62), termasuk PABRIK. |
| PENY_ROU | + penyusutan aset hak guna (K-64), termasuk PABRIK. |
| BUNGA_BANK | + bunga pinjaman berjangka dan rekening koran (K-70, K-71). |
| BUNGA_SEWA | + bunga sewa (K-64). |
| PDPT_BUNGA | − pendapatan bunga (K-100). |
| LABA_JUAL_ASET | − laba pelepasan aset (K-63); positif bila rugi. |
| LAIN_LAIN | − pendapatan (beban) lain-lain yang diisi (K-100). |
| PAJAK_KINI | + beban pajak kini (K-83). |
| PAJAK_TANGGUHAN | + beban (manfaat) pajak tangguhan (K-85); nol di paket ini. |
| AFKIR, VARIANS, JUAL_KHUSUS, PROVISI_BEBAN, PPH_FINAL, JASA_MANAJEMEN, SELISIH_KURS, DERIVATIF_LR, BEBAN_NRV, akun berawalan K18_, K20_, dan K3_ yang berjenis beban | Nol di paket ini (blok kosong, K-17 dan bagian F–N). |

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD26.PRODUK, L3.PRD26.KANAL, L3.PRD26.STASIUN, L3.PRD26.BAHAN, L3.PRD26.JENIS_ENERGI):
- produk `p` (satuan pcs hasil cetak): `kemasan karton lipat` (6 up per lembar plano), `label dan stiker` (40 up), `cetak komersial dan buku` (up 0,5: dua lembar plano per pcs; jilid lewat jasa subkon);
- kanal `c`: `pelanggan merek dan korporasi`, `penerbit dan agen`, `instansi dan lembaga`, `daring`. Semua kanal kena PPN keluaran penuh (porsi 1). Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing);
- stasiun `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `pra-cetak dan plate`, `potong plano`, `cetak`, `finishing`, `uji dan kemas`. Dua atribut per stasiun, ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai yang sama:
  - golongan `L3.PRD26.GRUP_STASIUN` (K-21, K-21a, K-22): `LAIN` untuk pra-cetak dan plate, potong plano, finishing; `CETAK` untuk cetak; `QC` untuk uji dan kemas;
  - basis upah `L3.PRD26.BASIS_UPAH_L3` (K-33): `BULANAN` untuk pra-cetak dan plate serta cetak; `JAM` untuk potong plano serta uji dan kemas; `BORONG` untuk finishing;
- bahan `m`: `kertas dan karton` (lembar plano), `plate` (lembar plate), `tinta` (kg), `film dan varnish` (m²), `lem dan bahan finishing` (satuan), `jasa subkon` (jasa per pcs), `karton kemas` (satuan). Nama `kertas dan karton`, `plate`, `tinta`, `film dan varnish`, `lem dan bahan finishing`, `jasa subkon`, `karton kemas`, serta nama stasiun `cetak` dan `uji dan kemas`, dirujuk langsung oleh lapis khusus dan wajib persis; nama yang berbeda membuat angka resep atau reject itu tidak masuk engine (nol);
- energi `j`: `listrik`, `gas`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `mesin cetak offset dan CTP` (PABRIK), `mesin potong dan finishing` (PABRIK), `mesin pons otomatis baru` (PABRIK; aset baru, belanja Januari dan Februari, siap pakai Februari), `kendaraan distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM);
- sewa `l`: `gudang kertas`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); basis pakai `MASUK`, `PROSES`, `BAGUS` (L2.E2.BASIS_PAKAI, K-25); titik pakai `YA` (L2.E2.STASIUN_PROSES, hanya `cetak`); golongan stasiun dan basis upah seperti di atas. Penanda rute (L2.E2.TIDAK_LEWAT) tidak diisi.

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini tidak ada pembagi yang bernilai nol. Perlakuan bila nol:
- up (K-24, K-22): lembar per pcs, tinta per pcs, dan bagian jalan jam mesin cetak nol;
- pcs per job (K-10a, K-24, K-22): bagian revisi di harga, plate per pcs, dan bagian make-ready jam mesin cetak nol;
- lembar per jam mesin cetak (K-22): bagian jalan jam mesin cetak nol;
- jam kerja kotor stasiun (K-20): bagian setup dari persen henti nol;
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol. Jasa subkon tidak punya stok awal, tetapi pembeliannya selalu positif selama ada produksi cetak komersial dan buku;
- stok barang jadi awal + produksi (K-35): biaya per unit nol;
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 butir 2): biaya shift stasiun itu tidak dialokasi;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 butir 3), dan hasil kali (1 − reject) kelima stasiun (K-21a; reject 100%). Ketiganya tidak nol di masukan ini.
