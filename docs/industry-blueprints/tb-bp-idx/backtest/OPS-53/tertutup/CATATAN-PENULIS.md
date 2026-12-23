# CATATAN PENULIS KEBIJAKAN OPS-53 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Bagian "Revisi 10" di akhir memuat keadaan terkini; angka hasil di bagian lain yang bertanda "sebelum revisi 10" adalah riwayat. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md. Status: usulan.

## Dasar dan pemeriksaan sendiri
- Registry L1, L2-IF, dan L2-E8 identik (`cmp`) dengan OPS-50 dan OPS-52. Bagian A dan F–N disalin dari teks OPS-50 (masukan lapis umumnya paling dekat), lalu disesuaikan ke masukan paket ini. Bagian B–E, O, dan P ditulis untuk paket ini.
- Sebelum revisi 10: `hitung_tangan.py` lawan keluaran mandor `/tmp/s7/f/OPS-53` (mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 792 dari 792 sel; TB 102 akun × 3 = 306 sel, 0 beda (8 akun bernilai nol tidak punya baris di hitung tangan).
- Batas bukti: skrip itu ditulis pihak yang membaca rumus, dan selesai sebelum kalimat kebijakan ditulis. Lapis umum dan pool-nya disalin dari skrip OPS-50. Kecocokannya membuktikan pemahaman atas rumus, bukan bahwa kalimatnya cukup jelas bagi pembaca lain. Itu baru teruji oleh penyusun kunci.
- `periksa_penulis.py`: semua 90 input engine dan lapis khusus disebut; tidak ada id asing, sisa penanda, fungsi rumus, atau rujukan K-nn yatim.
- Sebelum revisi 10: `bukti_mutasi.py`: 25 dari 25 mutasi mengubah pos kunci di hitung tangan. Uji dengan mesin tetap tugas mandor.

## K-nn lapis umum yang diubah
Tanda † diberikan otomatis oleh `bangun_kebijakan.py` bila teksnya berbeda dari kerangka penyiap: 49 dari 56 nomor. Yang tetap: K-03, 04, 67, 70, 72, 86, 87. Banyak † hanya berarti angka masukan ditambahkan. Yang **perlakuannya** berbeda dari kerangka: K-44, K-52, K-56, K-58, K-65, K-66, K-80 dan K-90 (dasar tagihan), K-81, K-82/84/85/95/96/102 (saldo bertanda), K-94, K-101, K-103 (kapitalisasi di investasi).
Nomor baru di bagian engine: K-38 (pembagian jam dan biaya ke lokasi), hanya untuk pos rinci; tidak memengaruhi laporan.

## Blok shift dan tarif pool
Engine E8 tidak punya blok shift. Tarif pool pemeliharaan alat, kendaraan, dan utilitas ketiganya diisi dan teruji.

## Dampak butir RUMUS-DICURIGAI 1, 2, 5 di paket ini (riwayat, sebelum revisi 10)
Butir 1 dan 2 sudah diperbaiki di registry; butir 5 kini punya isian sisa masa yang masih kosong. Dihitung sebelum revisi pada hitung tangan sebagai andaian. Beda = sesudah perbaikan − sekarang, juta rupiah, Jan / Feb / Mar. Ketiganya **hidup** di masukan ini. Kas tetap di atas kas minimum di ketiga andaian, jadi revolver dan bunga tidak berubah.

### Butir 1: utang gaji kelompok langsung tercatat dua kali
Sekarang: `L2.E8.UTANG_GAJI` 99,288 / 109,519 / 99,288 (saldo pembuka 85), di atas `L1.9.UTANG_GAJI[LANGSUNG]` 165,480 / 182,532 / 165,480.

| Pos kunci | Jan | Feb | Mar |
|---|---|---|---|
| L1.15.MK_LIAB, L1.15.TOTAL_LIAB | −99,288 | −109,519 | −99,288 |
| L1.15.KAS, L1.15.TOTAL_ASET, AKUN:KAS | −14,288 | −24,519 | −14,288 |
| L1.15.AK_OPERASI, L1.15.ARUS_KAS_BERSIH | −14,288 | −10,231 | +10,231 |
| L1.15.EKUITAS, L1.13.SALDO_LABA (AKUN:SALDO_LABA kredit bertambah) | +85,000 | +85,000 | +85,000 |

- Laba rugi tidak berubah.
- Tabel itu menganggap saldo pembuka engine 85 juta dihapus dan saldo laba pembuka naik 85 juta. Bila data tidak disesuaikan, neraca berselisih 85 juta tiap bulan.
- `AKUN:K8_UTANG_GAJI` dan pos rinci `L2.E8.UTANG_GAJI` ikut nol bila barisnya dibuang (6 sel), dan tetap bila hanya dikeluarkan dari ekspor.
- Yang berubah 30 sel, belum termasuk 6 sel itu.

### Butir 2: PPN atas uang muka kontrak
Uang muka diterima 300 juta (kawasan komersial, Januari) dan 150 juta (pabrik, Maret), keduanya kena PPN penuh dan habis diakui di bulan yang sama. PPN 49,5 juta tidak pernah dipungut.

| Pos kunci | Jan | Feb | Mar |
|---|---|---|---|
| L1.13.PPN_KELUARAN | +33,0 | 0 | +16,5 |
| L1.13.SETOR_PPN | 0 | +33,0 | 0 |
| L1.13.SALDO_PPN, L1.15.MK_LIAB, L1.15.TOTAL_LIAB (AKUN:UTANG_PPN kredit bertambah) | +33,0 | 0 | +16,5 |
| L1.15.KAS, L1.15.TOTAL_ASET, AKUN:KAS | +33,0 | 0 | +16,5 |
| L1.15.AK_OPERASI, L1.15.ARUS_KAS_BERSIH | +33,0 | −33,0 | +16,5 |

23 sel kunci berubah; tidak ada pos rinci dan laba rugi yang berubah. Saldo pembuka uang muka 150 juta (pabrik 100, kawasan komersial 50) juga diakui di Januari tanpa PPN; apakah PPN-nya sudah dipungut di 2026 tidak dapat diketahui dari masukan, jadi tidak dihitung di sini.

### Butir 5: saldo pembuka aset pengembangan tidak diamortisasi
Saldo pembuka 60 juta. Sisa masanya **tidak ada di masukan**; angka di bawah memakai 36 bulan penuh sebagai andaian, dan berbanding terbalik dengan sisa masa.

| Pos kunci | Jan | Feb | Mar |
|---|---|---|---|
| L2.E8.AMORT_PENGEMBANGAN (rinci), L1.15.HPP, L1.15.PENY_TOTAL | +1,667 | +1,667 | +1,667 |
| L1.15.LABA_KOTOR, L1.15.EBIT, L1.15.LSP | −1,667 | −1,667 | −1,667 |
| L1.13.PPH | −0,367 | −0,367 | −0,367 |
| L1.15.LABA_BERSIH, L1.15.LABA_KOMPREHENSIF | −1,300 | −1,300 | −1,300 |
| L2.E8.SALDO_PENGEMBANGAN (rinci), L1.15.TOTAL_ASET, AKUN:K18_ASET_PENGEMBANGAN | −1,667 | −3,333 | −5,000 |
| L1.13.PPH_YTD, L1.13.UTANG_PPH, L1.15.MK_LIAB, L1.15.TOTAL_LIAB | −0,367 | −0,733 | −1,100 |
| L1.15.EKUITAS, L1.13.SALDO_LABA | −1,300 | −2,600 | −3,900 |

66 sel kunci berubah, termasuk akun K18_BEBAN_AMORT_PENGEMBANGAN (+1,667 / +3,333 / +5,000 kumulatif), PAJAK_KINI, UTANG_PPH, SALDO_LABA. Kas dan EBITDA tidak berubah. Amortisasi sekarang hanya 0,203 / 0,405 / 0,730 juta.

## Keraguan atas rumus (urut penting, di luar butir 1, 2, 5)
1. **Pos 24 jam dihitung dengan hari kerja.** `JAM_UNIT_LOKASI` memakai `L1.1.HARI_KERJA` untuk semua lingkup. Bila pos keamanan dijaga tiap hari kalender, jam dibutuhkannya Januari 9.486, bukan 7.956, dan utilisasinya terhadap jam tersedia sekarang 1,058 / 0,867 / 1,058, bukan 0,887 / 0,743 / 0,887. Kekurangan tenaga jaga tidak terlihat, dan beban tenaga menganggur lebih saji. (Celah 2 CATATAN-PAKET.)
2. **Jam lembur menjadi beban tenaga menganggur.** `JAM_LEMBUR` menambah penyebut `TERSERAP_PCT` tanpa menambah jam dibutuhkan. `BENCH` 96,3 / 267,0 / 102,0 juta; tanpa jam lembur di penyebut 66,8 / 260,8 / 58,9 juta. Jumlah beban pokok tidak berubah, hanya pembagian lingkup lawan menganggur. Di Maret tiap peran punya kapasitas reguler cukup (utilisasi di bawah 1), jadi lembur sebenarnya tidak dibutuhkan oleh hitungan jam.
3. **Pool penyusutan mengikuti jam alat yang dijumlah lurus.** Penyusutan gudang sewa dan semua kendaraan dibagi memakai jumlah jam mesin poles, genset, dan kendaraan. Pekerjaan tambahan menyerap 34% / 28% / 39% pool (20,6 / 23,9 / 36,6 juta) walau pendapatannya hanya sekitar 6% / 5% / 7%. Hanya memengaruhi beban pokok per lingkup dan margin per lokasi.
4. **m² dan order dijumlah dalam satu dimensi.** Basis pool lisensi `VOL_KERJA_P` membuat pekerjaan tambahan hampir tidak menanggung lisensi (78 dari 460.078), dan `IF_VOL_JUAL` per lokasi mencampur dua satuan. Bila ongkos kirim per unit kelak diisi, hasilnya tidak bermakna. (Celah 3.)
5. **Jam pos kosong tidak masuk hitungan jam.** Pos kosong hanya menimbulkan potongan KPI; jam dibutuhkan, jam terisi, dan biaya tenaga tetap seolah pos terisi. Potongan KPI juga hilang diam-diam bila pendapatan sel itu nol, karena penjaga pembagi memberi persen nol. (Celah 5, sebagian.)

Keraguan lain (lebih kecil):
- Biaya order tanpa tagihan tersebar ke lokasi menurut order ditagih (`BIAYA_LOKASI`), jadi pabrik ikut menanggung order gratis di dua lokasi lain.
- `CEK_MARGIN_LOKASI` tidak pernah nol: 94,1 / 291,3 / 99,8 juta (94,2 / 291,4 / 99,9 sesudah revisi 10) = tenaga menganggur + kapasitas menganggur + amortisasi − penagihan ulang dinas (celah 4).
- Tarif (`BIAYA_DASAR_UNIT` × markup) tidak terhubung ke biaya model (celah 6).
- Satu tarif upah rata-rata per jam untuk teknisi dan petugas kebersihan (`UPAH_PRODUK`).
- Porsi mutu dan tunggu tidak menambah jam alat; kendaraan yang dipakai selama perjalanan tidak ikut.

## Mutasi yang hanya tertangkap sebagian kunci (menurut hitung tangan)
- **Hanya kunci rinci:** "bagian bertarif pemeliharaan alat dibagi ke lini menurut jam orang".
- **Akun TB dan kunci rinci, tanpa pos laporan:** "jam tersedia memakai hari kalender", "porsi kapasitas terserap tanpa lembur" (K8_BENCH), dan "faktor serap memakai utilisasi tertagih" (IDLE).
- **Laporan dan TB, tanpa pos rinci:** "kapitalisasi pengembangan masuk dasar PPN masukan" dan "amortisasi pengembangan tidak masuk beban pokok".

## Cabang tak teruji (masukan ini)
- Uang muka kontrak yang tersisa ke bulan berikut dan pengakuan yang dibatasi pendapatan (`MIN` selalu memilih uang muka; liabilitas kontrak nol di tiap akhir bulan); dasar tagihan negatif. Pengakuan saldo pembuka **teruji**.
- Porsi terserap terpotong 1; jam dibutuhkan melebihi kapasitas; teknisi atau petugas keamanan sebagai peran penentu. Faktor serap di bawah 1 **teruji** (Februari).
- Diskon kontrak, sehingga dasar potongan KPI = pendapatan kotor saja.
- Penjaga pembagi: lingkup × lokasi tanpa pendapatan, lingkup tanpa unit ditagih, dan semua pembagi lain; produktivitas kosong **teruji**.
- Produktivitas dan jam per order terisi bersamaan pada satu pasangan; luas dan order terisi bersamaan pada satu sel.
- Porsi kena PPN di bawah 1; PPN lebih bayar; lantai nol PPh tahun berjalan. PPh lebih bayar (Februari, Maret) dan beban pajak kini negatif (Februari) **teruji**.
- Pembelian terpotong nol: jumlah dibeli positif di ketiga bulan.
- Penarikan revolver dan plafon: hanya pelunasan penuh (Januari) yang teruji.
- Komisi; pengiriman; listing; skenario L1.17; valas; penjualan internal; uang muka pelanggan lapis umum; talangan; PPh final; derivatif; kas dibatasi; jumlah orang khusus.
- Masa amortisasi berubah antarbulan, habis dalam horizon, atau kosong; aset habis umur; rugi pelepasan; pencairan pinjaman.
- Baris AKTUAL dan CEK yang merujuknya.

## Celah registry baru
Belum tercantum di CATATAN-PAKET: keraguan 2 (lembur menaikkan beban menganggur), keraguan 3 (penyusutan gudang sewa dan kendaraan mengikuti jam alat yang dijumlah lurus), dan potongan KPI yang hilang bila pendapatan nol. Celah 1 dan celah 7 (galat `KEPATUHAN_PPM`) CATATAN-PAKET sudah tertutup oleh penjaga pembagi di registry sekarang: `galat.csv` mandor hanya berisi satu peringatan `STOK_TARGET`.

## Berkas
`bangun_kebijakan.py` menyusun `../KEBIJAKAN.md` dari `kepala.md`, `bagian_A.md`, `bagian_BE.md`, `bagian_FN.md`, `bagian_OP.md`; tidak membaca paket lain. Lainnya: `hitung_tangan.py`, `periksa_penulis.py`, `bukti_mutasi.py`, `MUTASI.csv`, `KEBIJAKAN-kerangka-asli.md`. `dampak_curiga.py` dihapus pada revisi 10 (andaiannya sudah diputuskan; hasilnya ada di bagian riwayat di atas).

## Revisi 10
**K-nn yang berubah:** K-02, K-15, K-16 (angka), K-19, K-28, K-34 (dihapus), K-56, K-80, K-83 (angka), K-96, K-103; bagian O.1, O.2, dan P (b).

**Pemeriksaan** (`hitung_tangan.py` lawan `/tmp/s7/f/OPS-53` sesudah revisi; mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel; TB 103 akun, 309 dari 309 sel; POS-RINCI 40 pos, 798 dari 798 sel; semua baris yang dihitung 2.613 sel, 0 beda. Jumlah akun laba rugi TB + laba kumulatif − `IDLE` − `K8_BENCH` = 0 di ketiga bulan. Skrip disesuaikan dengan membaca rumus baru, jadi batas bukti di atas tetap berlaku.

**Pos rinci:** `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN` (per lokasi).

**Mutasi:** 29 baris, 29 mengubah pos kunci di hitung tangan; uji mesin oleh mandor. `../MUTASI.csv` di akar paket adalah salinan lama yang bukan tulisan saya; tidak saya sentuh.
- Dihapus: "utang gaji tenaga jasa tanpa upah harian".
- Potongan diganti: "kapitalisasi pengembangan tidak mengurangi pool upah tidak langsung" (` - L2.E8.KAPITAL_SDM_TL`).
- Baru: dasar PPN tanpa uang muka (`IF_DASAR_PPN`), penagihan ulang memuat order tanpa tagihan (`PDPT_TAGIH_DINAS`), utang gaji langsung dicatat lagi di liabilitas engine (`IF_LIAB_OPS_LAIN`), gaji staf dikapitalisasi seluruhnya (`KAPITAL_STAF`), saldo pembuka diamortisasi memakai masa amortisasi (`PENGEMBANGAN_AWAL_LEPAS`).
- Akun `K8_HPP` diuji lewat mutasi lama "biaya bahan dinilai harga beli".
- "utang gaji tenaga langsung dicatat lagi" tidak tertangkap pos rinci, hanya laporan dan TB. Menghapus liabilitas kontrak dari ekspor itu tidak dipakai sebagai mutasi: saldonya nol di tiap akhir bulan, jadi angkanya tidak bergerak.

**Cabang tak teruji tambahan:** sisa masa saldo pembuka pengembangan terisi (cicilan dan berhentinya); unit dikerjakan nol di penagihan ulang; uang muka diterima dengan porsi kena PPN di bawah 1.

**Keraguan sesudah revisi:**
1. Saldo pembuka aset pengembangan 60 juta tetap tidak diamortisasi selama `SISA_MASA_PENGEMBANGAN` kosong. Kosong = nol, sedangkan isian serupa untuk biaya dibayar di muka (`L1.12.SISA_MASA_AWAL`) jatuh ke masa manfaat, dan tidak ada cek yang memperingatkan. Dengan andaian 36 bulan, beban kurang 1,667 juta per bulan.
2. Anggapan bahwa PPN atas saldo pembuka uang muka (150 juta, diakui Januari) sudah dipungut sebelum horizon tidak punya bukti di masukan. Bila belum, PPN 16,5 juta tidak pernah tercatat. Registry tidak punya isian untuk membedakannya.
3. `IDLE` dan `K8_BENCH` masih tercatat ganda di TB menurut sifat, tanpa akun lawan seperti `KAPITALISASI_BIAYA`, jadi jumlah akun laba rugi TB belum sama dengan laba laporan.

Keraguan 1 sampai 5 di bagian lama tidak tersentuh revisi ini.
