# CATATAN PENULIS KEBIJAKAN OPS-50 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md. Status: usulan.

**Bagian-bagian di bawah ditulis SEBELUM revisi registry 10. Yang berlaku sekarang ada di bagian "Revisi 10" di akhir berkas.**

## Dasar dan pemeriksaan sendiri
- Registry L1, L2-E8, dan L2-IF identik (`cmp`/`diff`) dengan OPS-54. Bagian A dan F–N disusun dari teks OPS-54 (lulus kunci) dengan K-nn yang diganti lewat `ganti_AFN.md` (memakai bentuk kalimat OPS-55 untuk saldo bertanda). Bagian B–E, O, dan P ditulis untuk paket ini.
- `hitung_tangan.py` lawan keluaran mandor `/tmp/s7/f/OPS-50` (mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 672 dari 672 sel; TB 102 akun × 3 = 306 sel, 0 beda (8 akun bernilai nol tidak punya baris di hitung tangan); semua baris yang dihitung 2.436 sel, 0 beda.
- Batas bukti: skrip itu ditulis pihak yang membaca rumus, dan selesai sebelum kalimat kebijakan ditulis. Lapis umumnya disalin dari skrip OPS-55. Kecocokannya membuktikan pemahaman atas rumus, bukan bahwa kalimatnya cukup jelas bagi pembaca lain. Itu baru teruji oleh penyusun kunci.
- `periksa_penulis.py`: semua 101 input engine dan lapis khusus disebut; tidak ada id asing, sisa penanda, fungsi rumus, atau rujukan K-nn yatim.
- `bukti_mutasi.py`: 24 dari 24 mutasi mengubah pos kunci di hitung tangan. Uji dengan mesin tetap tugas mandor.

## K-nn lapis umum yang diubah
Tanda † diberikan otomatis oleh `bangun_kebijakan.py` bila teksnya berbeda dari kerangka penyiap: 49 dari 56 nomor. Yang tidak berubah: K-03, 04, 67, 70, 72, 86, 87. Banyak † hanya berarti angka masukan ditambahkan. Yang **perlakuannya** berbeda dari kerangka: K-41 (tanpa penagihan ulang), K-44, K-52, K-56, K-58, K-65 (sisa masa saldo pembuka), K-66, K-80 dan K-90 (dasar tagihan), K-81, K-82/84/85/95/96/102 (saldo PPN, utang PPh, dan pajak tangguhan bertanda), K-94, K-101, K-103 (kapitalisasi di investasi).

## Blok shift dan tarif pool
Engine E8 tidak punya blok shift. Tarif pool pemeliharaan alat, kendaraan, dan utilitas ketiganya diisi dan teruji.

## Dampak butir RUMUS-DICURIGAI yang belum diputuskan (1, 2, 5) di paket ini
(Sejarah: ketiga butir sudah diputuskan di revisi 10.) Dihitung pada hitung tangan sebelum revisi (andaian; registry waktu itu tidak diubah). Beda = sesudah perbaikan − sekarang, juta rupiah, Jan / Feb / Mar. Ketiganya **hidup** di masukan ini.

### Butir 1: utang gaji kelompok langsung tercatat dua kali
Sekarang: `L2.E8.UTANG_GAJI` 41,558 / 45,757 / 41,558 (saldo pembuka 40), di atas `L1.9.UTANG_GAJI[LANGSUNG]` 69,264 / 76,261 / 69,264.

| Pos kunci | Jan | Feb | Mar |
|---|---|---|---|
| L1.15.MK_LIAB | −41,558 | −45,757 | −41,558 |
| L1.15.TOTAL_LIAB | −41,558 | −45,757 | −40,000 |
| L1.15.KAS, L1.15.TOTAL_ASET, AKUN:KAS | −1,558 | −5,757 | 0 |
| L1.15.AK_OPERASI | −1,558 | −4,198 | +4,198 |
| L1.15.AK_PENDANAAN (tarikan revolver) | 0 | 0 | +1,558 |
| L1.15.ARUS_KAS_BERSIH | −1,558 | −4,198 | +5,757 |
| AKUN:UTANG_BANK (kredit bertambah) | 0 | 0 | −1,558 |
| L1.15.EKUITAS, L1.13.SALDO_LABA (saldo pembuka dipindah) | +40 | +40 | +40 |

- Kas Maret tidak berubah karena sudah di kas minimum; selisihnya pindah ke revolver.
- Tabel itu menganggap saldo pembuka engine 40 juta dihapus dan saldo laba pembuka naik 40 juta. Bila data tidak disesuaikan, ekuitas tetap dan neraca berselisih 40 juta tiap bulan.
- `AKUN:K8_UTANG_GAJI` dan pos rinci `L2.E8.UTANG_GAJI` ikut nol bila barisnya dibuang (6 sel), dan tetap bila hanya dikeluarkan dari ekspor. `AKUN:SALDO_LABA` berubah −40. Laba rugi tidak berubah.
- Pos yang berubah: 29 sel, belum termasuk 6 sel itu.

### Butir 2: PPN atas uang muka kontrak
Uang muka diterima 250 juta (instansi pemerintah, Januari) dan 150 juta (kontrak korporasi, Februari), dua-duanya kena PPN penuh.

| Pos kunci | Jan | Feb | Mar |
|---|---|---|---|
| L1.13.PPN_KELUARAN | +27,5 | +16,5 | 0 |
| L1.13.SETOR_PPN | 0 | +27,5 | +16,5 |
| L1.13.SALDO_PPN, L1.15.MK_LIAB, L1.15.TOTAL_LIAB | +27,5 | +16,5 | 0 |
| L1.15.KAS, L1.15.TOTAL_ASET, AKUN:KAS | +27,5 | +16,5 | 0 |
| L1.15.AK_OPERASI, L1.15.ARUS_KAS_BERSIH | +27,5 | −11,0 | −16,5 |
| AKUN:UTANG_PPN | −27,5 | −16,5 | 0 |

- 24 sel kunci berubah; tidak ada pos rinci dan laba rugi yang berubah.
- Pendapatan yang dilunasi uang muka 380,473 / 219,527 / 0 juta, jadi PPN yang tidak pernah dipungut 41,852 / 24,148 / 0 juta. Jumlah 66 juta itu terdiri atas 44 juta dari uang muka baru dan 22 juta dari saldo pembuka 200 juta; perbaikan yang diusulkan hanya menutup 44 juta (yang 22 juta dianggap sudah dipungut sebelum horizon).

### Butir 5: saldo pembuka aset pengembangan tidak diamortisasi
Saldo pembuka 150 juta. Sisa masanya **tidak ada di masukan**; angka di bawah memakai 36 bulan penuh sebagai andaian, dan berbanding terbalik dengan sisa masa.

| Pos kunci | Jan | Feb | Mar |
|---|---|---|---|
| L2.E8.AMORT_PENGEMBANGAN (rinci), L1.15.HPP, L1.15.PENY_TOTAL | +4,167 | +4,167 | +4,167 |
| L1.15.LABA_KOTOR, L1.15.EBIT, L1.15.LSP | −4,167 | −4,167 | −4,167 |
| L1.13.PPH | −0,917 | −0,917 | −0,917 |
| L1.15.LABA_BERSIH, L1.15.LABA_KOMPREHENSIF | −3,250 | −3,250 | −3,250 |
| L2.E8.SALDO_PENGEMBANGAN (rinci), L1.15.TOTAL_ASET, AKUN:K18_ASET_PENGEMBANGAN | −4,167 | −8,333 | −12,500 |
| L1.13.PPH_YTD, L1.13.UTANG_PPH, L1.15.MK_LIAB, L1.15.TOTAL_LIAB | −0,917 | −1,833 | −2,750 |
| L1.15.EKUITAS, L1.13.SALDO_LABA | −3,250 | −6,500 | −9,750 |

- 66 sel kunci berubah, termasuk akun K18_BEBAN_AMORT_PENGEMBANGAN (+4,167 / +8,333 / +12,500 kumulatif), PAJAK_KINI, UTANG_PPH, SALDO_LABA. Kas dan EBITDA tidak berubah (angsuran PPh diisi tangan). Amortisasi sekarang hanya 0,608 / 1,419 / 1,825 juta.

## Keraguan atas rumus (urut penting, di luar butir 1, 2, 5)
1. **Sampel QC tidak memakai bahan dan instrumen.** `PORSI_QC` hanya mengisi `QC_PCT` (jam orang); `PAKAI` dan `JAM_ALAT_P` tidak memuatnya, padahal sampel QC ikut dianalisis. Bila ikut, biaya bahan bertambah sekitar 23,9 / 19,4 / 27,5 juta. (Celah 2 CATATAN-PAKET.)
2. **Pekerjaan ulang dan QC menambah jam petugas sampling dan verifikasi.** `ULANG_PCT + QC_PCT` dikenakan ke seluruh `JAM_UNIT`. Jam petugas sampling dari kedua porsi itu 215 / 173 / 245 jam, padahal pengulangan di laboratorium tidak memerlukan sampling ulang. (Celah 3.)
3. **Jam instrumen dijumlah lurus antar-instrumen.** Satu jam inkubator disamakan dengan satu jam kromatograf. Uji mikrobiologi (0,8 jam inkubasi per parameter) menyerap 41% sampai 43% pool penyusutan, pemeliharaan, dan utilitas. Kalibrasi alat, yang tanpa jam instrumen, tidak menerima penyusutan sama sekali, termasuk penyusutan gedung dan kendaraan. Hanya memengaruhi beban pokok per lini, bukan jumlahnya.
4. **Kendaraan dibebankan lewat dua jalur dan tarifnya mengikuti jam semua peran.** Perjalanan sampling per km (94,2 / 76,8 / 108,7 juta) berdiri di samping pool kendaraan (51,7 / 47,0 / 55,9 juta) dan penyusutan kendaraan di pool 3. `POOL_KENDARAAN_GERAK` memakai `JAM_ORANG_P`, yang hanya sekitar 20%-nya jam petugas sampling. Isinya mungkin tumpang tindih, tergantung isian.
5. **Lembur terencana tidak terkait biaya lembur.** `JAM_LEMBUR` (360 jam) hanya menambah penyebut `TERSERAP_PCT`, sehingga menaikkan beban tenaga menganggur; biaya lembur 10% dari dasar upah (36,4 juta per bulan) tetap dibayar walau Februari menganggur.

Keraguan lain (lebih kecil):
- Satu tarif upah rata-rata untuk ketiga peran (`UPAH_PRODUK` dibagi menurut jam), jadi lini yang banyak memakai penyelia tampak terlalu murah.
- Upah harian dibayar penuh menurut hari hadir walau jam menganggur ada di semua peran.
- `TAGIHAN` tidak dibatasi nol; tidak terjadi di masukan ini.
- `PORSI_KENA_PPN` per pelanggan, bukan per lini; 0,2 untuk klinik mitra adalah campuran (celah 6 CATATAN-PAKET).
- `ORDER_TOLAK` berlabel order tetapi bersatuan parameter (celah 5); ditegaskan di K-12.
- Porsi pekerjaan ulang dijumlah lurus (`ULANG_BATCH + ULANG_HASIL`).
- `IF_DASAR_PPN_MASUKAN` selalu nol menurut identitas.
- Penagihan ulang perjalanan dianggap tunai, walau pelanggannya berkredit 14 sampai 60 hari.

## Mutasi yang hanya tertangkap sebagian kunci (menurut hitung tangan)
- **Hanya kunci rinci:** "waktu henti tanpa jam kalibrasi" (`HENTI_PCT`; memo) dan "bagian bertarif pemeliharaan alat dibagi ke lini menurut jam orang" (`OVH_GERAK`, `OVH_PRODUK`, `HPP`).
- **Akun TB dan kunci rinci, tanpa pos laporan** (hanya memindahkan angka antara lini dan beban menganggur): "jam tersedia memakai hari kalender" (IDLE, K8_BENCH), "porsi kapasitas terserap tanpa lembur" (K8_BENCH), "faktor serap memakai utilisasi tertagih" (IDLE).
- **Laporan dan TB, tanpa pos rinci:** "kapitalisasi pengembangan masuk dasar PPN masukan" dan "amortisasi pengembangan tidak masuk beban pokok".
- Tidak satu pun dari 24 mutasi memutus keseimbangan neraca menurut hitung tangan (kas menampung selisihnya), jadi cek neraca saja tidak menangkapnya.

## Cabang tak teruji (masukan ini)
- Skenario L1.17; valas (`HARGA_USD`, kurs, porsi valas); penjualan internal; pengiriman; uang muka pelanggan lapis umum; talangan; PPh final; derivatif; kas dibatasi; jumlah orang khusus.
- Dasar tagihan negatif; saldo liabilitas kontrak yang tersisa lebih dari satu bulan; PPN lebih bayar; PPh lebih bayar; lantai nol PPh; beban pajak kini negatif.
- Pembelian terpotong nol (`MAKS`): jumlah dibeli positif di semua bahan dan bulan.
- Porsi terserap terpotong 1: tertinggi 0,961. Faktor serap **teruji** di kedua sisi (Februari 0,9465; Januari dan Maret terpotong 1).
- Peran penentu selain analis laboratorium.
- Pool tanpa basis (`IDLE` menerima isi pool) dan semua cabang penjaga pembagi lain, kecuali injeksi nol di memo `BIAYA_INJEKSI`.
- Masa amortisasi berubah antarbulan atau habis dalam horizon; masa kosong.
- Porsi tunggu selain kalibrasi alat; potongan SLA pada pelanggan tanpa diskon.
- Aset yang umurnya habis dalam horizon; rugi pelepasan; pencairan pinjaman; revolver menyentuh plafon. Pelunasan penuh (Januari) dan penarikan (Maret) **teruji**.
- Baris AKTUAL dan CEK yang merujuknya.

## Celah registry baru
Belum tercantum di CATATAN-PAKET: keraguan 3 (jam instrumen dijumlah lurus antar-instrumen; kalibrasi alat bebas penyusutan gedung), 4 (kendaraan dua jalur, tarif mengikuti jam semua peran), dan 5 (lembur terencana lepas dari biaya lembur; pola yang sama dengan OPS-54). Catatan paket celah 1 dan galat `BIAYA_INJEKSI` sudah tertutup oleh penjaga pembagi di registry sekarang.

## Berkas
`bangun_kebijakan.py` menggabungkan `kepala.md`, `bagian_A.md`, `bagian_BE.md`, `bagian_FN.md`, `bagian_OP.md` menjadi `../KEBIJAKAN.md`. Sejak revisi 10 ia tidak lagi membaca teks OPS-54, supaya perubahan di sana tidak ikut terbawa. Lainnya: `hitung_tangan.py`, `periksa_penulis.py`, `bukti_mutasi.py`, `MUTASI.csv`, `KEBIJAKAN-kerangka-asli.md`. `ganti_AFN.md` dan `dampak_curiga.py` dihapus (isinya sudah masuk potongan; ketiga butirnya sudah diputuskan).

## Revisi 10
**K-nn yang berubah:** K-02, K-15, K-19, K-28, K-34 (dihapus), K-56, K-80, K-96, K-103; bagian O.1, O.2, dan P (b).

**Pemeriksaan** (`hitung_tangan.py` lawan `/tmp/s7/f/OPS-50` sesudah revisi; mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel; TB 103 akun, 309 dari 309 sel; POS-RINCI 40 pos, 681 dari 681 sel; semua baris 2.445 sel, 0 beda. Jumlah akun laba rugi TB + laba kumulatif − `IDLE` − `K8_BENCH` = 0 di ketiga bulan. Skrip disesuaikan dengan membaca rumus baru, jadi batas bukti di atas tetap berlaku.

**Pos rinci:** `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN` (per pelanggan).

**Mutasi:** 28 baris, 28 mengubah pos kunci di hitung tangan; uji mesin oleh mandor.
- Dihapus: "utang gaji tenaga jasa tanpa upah harian".
- Potongan diganti: "kapitalisasi pengembangan tidak mengurangi pool upah tidak langsung" (` - L2.E8.KAPITAL_SDM_TL`).
- Baru: dasar PPN tanpa uang muka (`IF_DASAR_PPN`), penagihan ulang memuat pekerjaan tanpa tagihan (`PDPT_TAGIH_DINAS`), liabilitas operasi engine tanpa liabilitas kontrak (`IF_LIAB_OPS_LAIN`), gaji staf dikapitalisasi seluruhnya (`KAPITAL_STAF`), saldo pembuka diamortisasi memakai masa amortisasi (`PENGEMBANGAN_AWAL_LEPAS`).
- Akun `K8_HPP` diuji lewat mutasi lama "biaya bahan dinilai harga beli".
- "liabilitas kontrak tidak masuk liabilitas operasi engine" tidak tertangkap pos rinci, hanya laporan dan TB.

**Cabang tak teruji tambahan:** sisa masa saldo pembuka pengembangan terisi (cicilan dan berhentinya); unit dikerjakan nol di penagihan ulang.

**Keraguan sesudah revisi:**
1. Saldo pembuka aset pengembangan 150 juta tetap tidak diamortisasi selama `SISA_MASA_PENGEMBANGAN` kosong. Kosong = nol, sedangkan blok serupa di prepaid (`L1.12.SISA_MASA_AWAL`) jatuh ke masa manfaat; dua arti "kosong" untuk isian yang mirip mudah keliru, dan tidak ada cek yang memperingatkan. Bila 36 bulan, beban kurang 4,167 juta per bulan.
2. Uang muka diakui penuh dalam satu dua bulan (`MIN(saldo + terima, pendapatan)`), tanpa jadwal kontrak. Karena PPN kini terutang di depan, waktu pengakuan tidak lagi memengaruhi PPN, tetapi tetap memengaruhi piutang.
3. `IDLE` dan `K8_BENCH` masih tercatat ganda di TB menurut sifat (tidak punya akun lawan seperti `KAPITALISASI_BIAYA`), jadi jumlah akun laba rugi TB belum sama dengan laba laporan.
Keraguan 1 sampai 5 di bagian lama (sampel QC, jam sampling ikut ulang, jam instrumen, kendaraan, lembur) tidak tersentuh revisi ini.
