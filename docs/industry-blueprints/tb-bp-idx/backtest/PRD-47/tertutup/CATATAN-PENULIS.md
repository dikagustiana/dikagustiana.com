# CATATAN PENULIS KEBIJAKAN PRD-47 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir (20 Des 2026). Registry `paket/` dibangun ulang 20 Des 01:31 dan sama persis dengan `kerja/paket/PRD-47`; registry L1, L2-E2, dan L2-E7 paket ini identik dengan PRD-04/PRD-24 (L1, E2) dan OPS-46 (E7). Masukan tidak diubah. Mesin tidak dijalankan.

## Cara memeriksa kalimat sendiri
- `hitung_tangan.py` menghitung ulang **seluruh** paket menurut kalimat KEBIJAKAN: volume terpasang kontrak, plant penuh (rute, reject, kapasitas, shift, bahan, energi, pool, upah, WIP, barang jadi, harga transfer), kontrak penuh (RAP dari biaya plant, nilai kontrak, VO, progres, EAC, pendapatan, termin, uang muka, retensi, aset kontrak, provisi, material, subkon, sewa, pool, upah), SDM, aset, sewa, prepaid, pajak, modal kerja, kas, revolver, dan semua pos laporan. Pembanding: keluaran mesin `/tmp/s7/f/PRD-47/hasil.csv` (20 Des 01:32, sesudah registry dibangun ulang; jadi sudah memuat `HC_STASIUN` dengan shift dan penjaga pembagi baru). Hasil: **894 sel dibandingkan, 0 beda** (toleransi 0,5 atau 1e-9 relatif), termasuk semua pos L1.15/L1.13 di POS-LAPORAN dan semua 39 pos rinci. Kerangka E2 + lapis umum disalin dari `skenario_prd24/kunci/hitung.py` (kunci PRD-24 yang cocok penuh), E7 ditulis dari kebijakan OPS-46.
- Akun TB (bagian O.2) diperiksa dengan membaca `/tmp/s7/f/PRD-47/tb_akhir.csv`, tidak dihitung ulang.
- `periksa_penulis.py`: semua id di KEBIJAKAN ada di DAFTAR-INPUT/POS-SALDO/POS-RINCI; semua input engine dan L3 disebut di baris Input; tidak ada fungsi rumus; tidak ada rujukan K tanpa definisi (126 K); POS-RINCI cocok registry; MUTASI terbaca parser.
- `bukti_mutasi.py`: 23 dari 23 mutasi mengubah pos laporan (L1.15/L1.13) dan/atau pos rinci menurut hitung tangan. `uji_mutasi_kunci.py` dengan mesin belum dijalankan (tugas mandor sesudah kunci ada).

## Lima keraguan terpenting
1. **Harga beli elemen di kontrak diisi tangan; catatan `L3.PRD47.ALIRAN` bertentangan dengan rumus (celah 1 catatan paket).** Tidak ada baris registry `TRANSFER_* → L2.E7.HARGA_LOKAL[m=elemen]`; `L2.E7.HARGA_LOKAL` elemen diisi angka = `L2.E2.HPP_UNIT` putaran mesin sebelumnya. Kebijakan (K-121, K-141) menyuruh penyusun kunci memakai angka isian apa adanya, sedangkan harga jual internal (`HARGA_PASOK_*`) dan acuan RAP (`TRANSFER_*`) memakai `HPP_UNIT` hasil hitung. Di masukan ini sama sampai banyak desimal, jadi `CEK_ELIMINASI_INTERNAL` 0; bila penyusun kunci menghitung `HPP_UNIT` sedikit berbeda dari mesin, biaya kontrak tetap memakai isian dan selisihnya hanya muncul di eliminasi beban pokok (`L1.15.HPP = IF_HPP − PDPT_INTERNAL`). ALIRAN berkata harga jual pasokan kosong; rumus memberi harga = `HPP_UNIT`. Kebijakan mengikuti rumus.
2. **Nilai kontrak infrastruktur dan anggaran mengambang tiap bulan (celah 2).** (Bagian nilai kontrak sudah diperbaiki di revisi 10, lihat bawah; bagian anggaran dan progres masih berlaku.) `HARGA_RAP_BAHAN[elemen] = HPP_UNIT` bulan berjalan, sehingga `RAP_TOTAL`, `NILAI_RAB`, `NILAI_KONTRAK_AWAL` infrastruktur (14,23 / 14,42 / 14,67 M, termasuk Januari sebelum tanda tangan), `HARGA_KONTRAK` (juga harga VO gedung Februari), `BAC_KUM`, dan `EV_BULAN` berubah tiap bulan. `EV_KUM` menjumlah nilai terpasang bulan-bulan dengan biaya satuan berbeda tanpa menilai ulang kumulatif lalu, jadi progres fisik bukan rasio yang konsisten. `UM_DITERIMA` memakai nilai Februari; `BUKU_PESANAN` Maret tidak memuat kenaikan nilai kontrak. Ditulis apa adanya (B.2 pembuka, K-111, K-113).
3. **Upah harian dan biaya shift saling dipikul antar-engine (celah 3).** `L1.9.UPAH_HARIAN[LANGSUNG] = L2.IF.UPAH_VARIABEL` (plant + shift + kontrak), lalu E2 memakai `(BIAYA_SDM[LANGSUNG] × 0,7 − L2.E2.IF_UPAH_VARIABEL)` sebagai sisa, sedangkan E7 memakai `BIAYA_SDM[LANGSUNG] × 0,3` seluruhnya menurut jam orang. Akibat: 70% upah harian kru ereksi masuk biaya produk plant (dan sebagian tertahan di persediaan precast), 30% upah harian plant dan shift pencetakan (14,3 juta Februari) masuk biaya kontrak dan EAC. Kebijakan menegaskannya di K-33, K-133, K-143.
4. **Basis volume produksi dan "per unit" mencampur m3 dan unit elemen.** Pool mutu dan laboratorium dialokasi menurut `VOL_PROD` (m3 beton + unit precast dijumlah apa adanya), sehingga beton siap pakai (±5.500 m3) memikul porsi jauh lebih besar dari precast (±800–1.050 unit). Memo `COGS_UNIT`, `MARGIN_UNIT_TOTAL`, `OVH_PER_UNIT`, `BAURAN_MUTU_TINGGI` juga membagi dengan jumlah campuran. Satu `KAP_PER_JAM` pencetakan untuk dua produk dengan jam mesin 0,9 dan 0,45 per unit membuat `CEK_KAP_UNIT[pencetakan]` Maret −21,3 (memo; catatan paket). K-01 dan K-29 menyebut penjumlahan apa adanya.
5. **Aset kontrak ikut porsi 70/30.** Crane ereksi baru (aset kontrak secara bisnis) bertujuan PABRIK, jadi penyusutannya 70% masuk pool penyusutan plant dan biaya precast; batching plant 30% masuk kontrak. Registry tidak punya tujuan aset per engine; porsi bersama tunggal (0,7/0,3) berlaku untuk SDM langsung, SDM pabrik, dan penyusutan sekaligus, padahal catatan `PORSI_BERSAMA_E2/E7` menyebut basis berbeda (jam orang untuk SDM, luas lantai untuk penyusutan).

## Kemungkinan celah registry lain
- `L3.PRD47.PASOK_*` membagi `PAKAI_M` elemen dengan `(1 + SKEN_VOL)` lalu `VOL_JUAL_BP` mengalikannya lagi; benar untuk skenario, tetapi pakai elemen juga memuat `SELISIH_PAKAI[elemen]`. Bila waste elemen diisi, plant memasok elemen yang "terbuang" di lapangan; itu mungkin dimaksud, tetapi tidak tertulis.
- `L2.E2.BEBAN_JUAL_LAIN` lewat `KIRIM_TOTAL` bergantung pada `L1.8.KIRIM_UNIT` kosong (catatan registry). Tidak ada cek yang menangkap bila keduanya diisi (biaya kirim ganda).
- Cek pembanding aktual lapis khusus (`CEK_PAKAI_OPNAME`, `CEK_BATCH`, `CEK_TIKET_KIRIM`, `CEK_CETAK`) tidak dijaga status bulan, jadi tidak nol di bulan BP (celah dikenal).
- Pembagi tanpa penjaga yang hidup: `L2.E2/E7.FAKTOR_SERAP` (÷ KAP_NORMAL), `L2.E2.UPAH_PRODUK` (÷ jumlah jam orang plant), `L2.E2.VARIANS_P`, `L2.E2.HPP_VAR` (memo, ÷ VOL_PROD), `L2.E2.INPUT_RANTAI` (reject 100%), `L2.E7.NILAI_RAB` (1 − markup), `L2.E7.HARGA_KONTRAK` (Σ RAP_LANGSUNG), `L2.E7.PROGRES_KUM` (÷ BAC_KUM). Tidak ada yang nol di masukan ini.
- `L2.E7.UPAH_PROYEK` dijaga `JAM_ORANG_TOTAL = 0`: bila kontrak tidak punya jam orang sebulan, 30% biaya SDM LANGSUNG hilang dari laba rugi (tidak ke kapasitas menganggur).

## Mutasi yang hanya tertangkap kunci rinci
Tidak ada menurut `bukti_mutasi.py`: 23 mutasi semuanya mengubah pos laporan. Lima mutasi lapis umum/eliminasi/kontrak (eliminasi beban pokok, utang usaha tanpa eliminasi, dasar piutang kanal pasokan, dasar PPN tanpa uang muka, dan sebagian retensi) tidak mengubah atau hampir tidak mengubah pos rinci; tertangkap lewat laporan saja. Mutasi `retensi ditagih tanpa retensi ditahan bulan itu` hanya mengubah satu pos rinci (`TAGIH_PIUTANG` gedung Maret) dan 17 sel laporan.

## Cabang tak teruji (rumus hidup yang tidak disentuh masukan ini)
- **E2 (plant):** retur dan biaya retur; produk KW; basis pakai BAGUS dan PROSES, stasiun titik pakai, rework; tarif borongan per produk; harga USD; porsi internal kanal lain; batas `MIN(SHIFT_CADANGAN, …)` tidak mengikat (dibutuhkan 1 = cadangan 1); jaga jam per shift nol; pool tanpa basis ke kapasitas menganggur; `MAKS(0, …)` volume produksi dan pembelian bahan (tidak pernah mengikat); varians bulan aktual; stasiun berbasis BULANAN (tidak ada); garansi, royalti, PPnBM, liabilitas rabat/retur, hak pengembalian, cukai/pita, cadangan NRV dan usang, kapitalisasi pengembangan.
- **E7 (kontrak):** harga VO diisi dan VO negatif; kerugian kontrak (EAC < nilai efektif di kedua kontrak); liabilitas kontrak (posisi neto selalu positif); batas saldo uang muka mengikat (tidak pernah); overhead keterlambatan; biaya engine lain; kapitalisasi pengembangan; harga USD; item BULANAN; `MAKS(0, …)` penerimaan material; pool tanpa basis; cabang `JAM_ORANG_TOTAL = 0` dan `EAC = 0`; porsi internal E7; retensi cair kontrak infrastruktur (Desember 2027, di luar horizon); tender menang lawan kontrak baru (memo).
- **Lapis khusus:** semua pembanding aktual; `KIRIM_PER_M3` kanal pasokan (kosong); skenario volume pada pasokan (`SKEN_VOL` kosong, jadi pembagian dan perkalian ulang tidak teruji).
- **Lapis umum:** valas, derivatif, kas dibatasi, talangan, uang muka pelanggan, PPh final, rugi fiskal, setoran modal, PPN dan PPh lebih bayar (saldo selalu positif), batas plafon revolver; pengiriman lapis umum (kosong); komisi kelas pemilik (kosong); semua skenario L1.17.

## Hal yang belum dikerjakan
- Akun TB laba rugi tidak dihitung ulang dengan tangan; kalimat O.2 dicocokkan dengan `tb_akhir.csv` mesin.
- Mutasi belum diuji dengan mesin (`uji_mutasi_kunci.py`); bukti hanya lewat hitung tangan penulis.
- Celah 1 sampai 3 catatan paket tetap terbuka (keputusan pemilik); kebijakan menggambarkan rumus apa adanya.

## Revisi 10 (22 Des 2026)

**Yang berubah.** Pembuka B.2, K-111, K-112 (nilai kontrak dari anggaran terkunci), K-117 (akun lawan kapitalisasi E7, laten), O.1 `NILAI_KONTRAK_AWAL`, O.2 akun `KAPITALISASI_BIAYA`, O.3 buku pesanan. Bagian A, F sampai N, dan P tidak disentuh, jadi bahan yang dibaca perakit OPS-33 dan OPS-44 dari bagian itu tetap sama. KEBIJAKAN lama disimpan di `KEBIJAKAN-sebelum-revisi10.md`.

**Rakitan.** `bangun_kebijakan.py` ternyata hanya membaca `tertutup/` paket ini; PRD-04 cuma disebut di komentar. Sebelum disunting, hasil rakitannya sama byte demi byte dengan KEBIJAKAN yang ada. Potongan yang diubah: `bagian_BE.md` dan `bagian_OP.md`.

**POS-RINCI.** Tetap 39 pos, tidak ada id mati. **MUTASI.** 23 mutasi lama masih terpasang dan masih mengubah pos menurut hitung tangan. Ditambah dua, jadi 25:
- `nilai kontrak dari anggaran tidak terkunci` (21 sel laporan, 5 sel rinci);
- `semua kontrak dianggap berlaku sejak awal horizon` (45 sel laporan, 8 sel rinci).

Mutasi belum diuji dengan mesin.

**Hitung tangan lawan mesin sesudah revisi** (`/tmp/s7/f/PRD-47`). `hitung_tangan.py`: 1.254 sel dibanding, 0 beda. Isinya semua pos POS-LAPORAN x 3 bulan, semua 39 pos rinci, dan 110 akun TB; 35 akun TB lain tidak dihitung dan nol di mesin. Akun TB kini benar-benar dihitung ulang, jadi butir pertama "Hal yang belum dikerjakan" di atas selesai. `periksa_rev10.py`: 38 sel pos laporan, pos rinci, dan akun TB berubah antara sebelum dan sesudah revisi, semuanya Maret, 38 cocok.

### Penelusuran sisa TB (hanya dicatat, tidak ada yang diperbaiki)
Jumlah akun laba rugi + laba bersih kumulatif = 903,211 / 1.872,519 / 2.836,695 juta. Seluruhnya terjelaskan, tanpa sisa:

| Juta, kumulatif | Januari | Februari | Maret |
|---|---|---|---|
| Upah langsung produk plant (`L2.E2.UPAH_PRODUK`) | 318,744 | 691,554 | 1.043,065 |
| Energi proses plant (`L2.E2.ENERGI`) | 115,591 | 239,886 | 379,478 |
| Overhead diserap produk plant (`L2.E2.OVH_PRODUK`) | 392,422 | 864,624 | 1.337,697 |
| **Biaya konversi plant = sisa yang dilaporkan perevisi** | **826,757** | **1.796,064** | **2.760,240** |
| `IDLE` plant | 35,880 | 35,880 | 35,880 |
| `IDLE` kontrak | 40,575 | 40,575 | 40,575 |
| **Selisih seluruhnya** | **903,211** | **1.872,519** | **2.836,695** |

Sebabnya: biaya konversi plant tercatat dua kali di sisi debit laba rugi. Pertama menurut sifat (gaji, penyusutan, `OVH_*`, `ENERGI`), kedua di dalam persediaan yang keluar lewat `HPP` dan `AFKIR`. E2 tidak punya akun kredit "biaya dibebankan ke persediaan" sebagai lawan bagian yang masuk biaya produksi. Bahan tidak ganda karena bahan hanya lewat akun persediaan.

Bila dirinci menurut akun sifat (bagian plant saja; jumlahnya = sisa + `IDLE` plant):

| Juta, kumulatif | Januari | Februari | Maret |
|---|---|---|---|
| 70% biaya SDM LANGSUNG (`GAJI_POKOK`, `UPAH_HARIAN`, `THR`, `BONUS`, `BPJS_*`) | 318,744 | 691,554 | 1.043,065 |
| 70% biaya SDM TIDAK_LANGSUNG (akun SDM yang sama) | 86,657 | 173,315 | 259,972 |
| 70% biaya SDM STAF_PABRIK (akun SDM yang sama) | 102,900 | 205,800 | 308,700 |
| 70% penyusutan PABRIK (`PENY`, `PENY_ROU`) | 68,250 | 165,118 | 261,985 |
| Tujuh akun `OVH_*` plant | 170,495 | 356,272 | 542,920 |
| `ENERGI` | 115,591 | 239,886 | 379,478 |
| **Jumlah** | **862,637** | **1.831,944** | **2.796,120** |

Dugaan lain yang gugur:
- kapitalisasi E2 tanpa akun lawan: porsinya kosong, nilainya nol;
- penjualan internal: pendapatan pasokan dan beban pokoknya sama-sama bruto di TB, jadi saling meniadakan;
- kontrak E7: upah dan overhead per kontrak tidak punya akun sendiri, jadi hanya `IDLE` kontrak yang ganda.

Angka itu tidak berubah oleh revisi 10. Sifatnya umum untuk E2: di PRD-24 biaya konversi dengan rumus yang sama adalah 1.548,0 / 3.463,9 / 5.237,9 juta, dan sisa selisihnya (65,8 juta) sama dengan `IDLE`. Laporan tidak terpengaruh karena dihitung dari rumus lapis umum, bukan dari TB. Bila mau dibereskan, E2 butuh akun lawan sebesar upah + energi + overhead produk, terpisah dari keputusan atas `IDLE`.

### Keraguan baru atas rumus sesudah revisi
1. **Kontrak lama tanpa saldo pembuka buku pesanan tidak pernah terkunci.** Penanda berlaku hanya menyala di bulan tanda tangan dalam horizon atau bila saldo pembuka `BUKU_PESANAN` tidak nol. Kontrak yang ditandatangani sebelum horizon dengan buku pesanan kosong tetap mengambang, tanpa cek yang memperingatkan. `BUKU_PESANAN` juga berlabel memo, padahal kini menentukan nilai kontrak.
2. **Kontrak bersaldo pembuka terkunci pada anggaran Januari, bukan nilai saat ditandatangani.** Bila nilainya dari anggaran, nilai Januari bisa berbeda dari nilai yang membentuk saldo pembuka pendapatan, dan bedanya masuk pendapatan Januari. Mengisi saldo pembuka `NILAI_KONTRAK_AWAL` saja tidak mencegahnya; `KONTRAK_BERLAKU` juga harus diisi.
3. **Harga per item masih bergerak.** `HARGA_KONTRAK` membagi nilai terkunci menurut bobot anggaran bulan berjalan, jadi harga VO tanpa isian ikut bergerak sesudah kontrak ditandatangani. Tidak berpengaruh ke laporan di sini karena VO satu-satunya ada di kontrak gedung (yang harganya juga bergerak menurut bobot).
4. **Mengosongkan nilai langsung di tengah jalan** membuat nilai bulan lalu diteruskan, bukan kembali ke anggaran. Mungkin memang dimaksud, tetapi tidak tertulis di catatan baris.

### Cabang tak teruji tambahan
Kontrak dari anggaran dengan saldo pembuka buku pesanan (terkunci di bulan pertama), kontrak yang ditandatangani di Januari, kontrak lama tanpa buku pesanan, dan kapitalisasi E7 dengan porsi terisi.

### Untuk mandor
`MUTASI.csv` di akar paket masih salinan lama (23 baris). `CATATAN-PAKET.md` celah 2 masih menyebut nilai kontrak mengambang; berkas itu tidak saya sentuh.

## Revisi 11 (22 Des 2026), jenis `tb`

**Yang berubah.** K-17, K-34, K-131, K-133, O.1 `L2.E7.IDLE`, O.2 (pembuka, `BIAYA_DISERAP`, `IDLE`, `KAPITALISASI_BIAYA`, kalimat penutup), dan satu butir P(b). `POS-RINCI.csv` tetap. KEBIJAKAN lama: `KEBIJAKAN-sebelum-revisi11.md`. Berkas revisi 10 tidak disentuh.

**Rakitan.** Sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan KEBIJAKAN yang ada; perakit hanya membaca `tertutup/` paket ini. Yang diubah: `bagian_BE.md` dan `bagian_OP.md`.

**Pemeriksaan.**
- `periksa_rev11.py`: 0 beda. Semua sel lama sama (`hasil.csv` 8.271 dari 8.271, `tb_akhir.csv` 429 dari 429). `BIAYA_DISERAP` dan `IDLE` menurut kalimat O.2 cocok 6 dari 6. Jumlah akun neraca nol. Akun laba rugi + laba kumulatif = `IDLE` = 76,455 juta di ketiga bulan.
- `hitung_tangan.py` diperbarui (biaya konversi, akun baru, tenaga langsung tanpa jam orang): 1.272 sel, 0 beda; 111 akun TB dihitung, sisanya nol di mesin.
- Penelusuran sisa TB di bagian Revisi 10 selesai: biaya konversi plant yang tercatat dua kali di sana kini punya akun lawan. Yang tertinggal hanya `IDLE`.

**Mutasi: 27 baris, semua terpasang.** 25 mutasi lama tetap. Belum diuji dengan mesin; `MUTASI.csv` di akar masih yang lama. Baru, menurut `bukti_mutasi.py` (laporan / rinci):
- `energi plant tidak masuk biaya konversi` (75 / 86);
- `tenaga langsung kontrak menganggur walau ada jam orang` (53 / 3). Cabang jam orang nol sendiri tidak teruji; mutasi ini hanya menguji penjaganya.

**Keraguan baru.** Plant tidak punya penjaga setara: bila jam orang semua produk plant nol, sisa upah langsung plant (K-33 butir 3) membagi dengan nol, bukan pindah ke beban menganggur. Tidak terjadi di masukan ini.
